"""Deterministic teaching examples; no model, network or real customer data."""
import asyncio
from collections.abc import Awaitable, Callable, Iterable, Mapping, Sequence
from typing import TypeVar

T = TypeVar('T')
R = TypeVar('R')


def normalize_order(raw: Mapping) -> dict:
    order_id = raw.get('id')
    item = raw.get('item')
    quantity = raw.get('quantity')
    if type(order_id) is not int or order_id < 1:
        raise ValueError('id must be a positive integer')
    if not isinstance(item, str) or not item.strip():
        raise ValueError('item must be nonempty text')
    if type(quantity) is not int or quantity < 1:
        raise ValueError('quantity must be a positive integer')
    return {'id': order_id, 'item': item.strip(), 'quantity': quantity}


def summarize_orders(rows: Iterable[Mapping]) -> dict[str, int]:
    totals: dict[str, int] = {}
    for raw in rows:
        row = normalize_order(raw)
        item = row['item']
        totals[item] = totals.get(item, 0) + row['quantity']
    return totals


class OrderService:
    def __init__(self, reader: Callable[[], Iterable[Mapping]]):
        self.reader = reader

    def summary(self) -> dict[str, int]:
        return summarize_orders(self.reader())


async def retry_read(read: Callable[[], Awaitable[R]], *, attempts: int = 2, timeout: float = 1.0) -> R:
    """Only a simulated read-only operation; not a general production retry policy."""
    if attempts < 1 or timeout <= 0:
        raise ValueError('attempts and timeout must be positive')
    for attempt in range(attempts):
        try:
            async with asyncio.timeout(timeout):
                return await read()
        except TimeoutError:
            if attempt == attempts - 1:
                raise
    raise AssertionError('unreachable')


async def bounded_map(read: Callable[[T], Awaitable[R]], values: Sequence[T], *, limit: int = 2) -> list[R]:
    """For small batches; bounded active I/O, not bounded total task creation."""
    if limit < 1:
        raise ValueError('limit must be positive')
    gate = asyncio.Semaphore(limit)

    async def one(value: T) -> R:
        async with gate:
            return await read(value)

    async with asyncio.TaskGroup() as group:
        tasks = [group.create_task(one(value)) for value in values]
    return [task.result() for task in tasks]
