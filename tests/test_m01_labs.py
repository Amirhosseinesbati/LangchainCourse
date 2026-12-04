import asyncio
import unittest
from shared.m01_labs import normalize_order, summarize_orders, OrderService, retry_read, bounded_map


class OrdersTests(unittest.TestCase):
    def test_normalize_strips_name(self):
        self.assertEqual(normalize_order({'id': 1, 'item': ' book ', 'quantity': 2}), {'id': 1, 'item': 'book', 'quantity': 2})

    def test_rejects_bool_quantity(self):
        with self.assertRaises(ValueError):
            normalize_order({'id': 1, 'item': 'book', 'quantity': True})

    def test_rejects_missing_field(self):
        with self.assertRaises(ValueError):
            normalize_order({'id': 1, 'item': 'book'})

    def test_summarize_groups_quantities(self):
        self.assertEqual(summarize_orders([{'id': 1, 'item': 'book', 'quantity': 2}, {'id': 2, 'item': 'book', 'quantity': 3}]), {'book': 5})

    def test_service_accepts_injected_reader(self):
        service = OrderService(lambda: [{'id': 1, 'item': 'pen', 'quantity': 3}])
        self.assertEqual(service.summary(), {'pen': 3})


class AsyncTests(unittest.IsolatedAsyncioTestCase):
    async def test_retry_recovers(self):
        calls = 0
        async def read():
            nonlocal calls
            calls += 1
            if calls == 1:
                raise TimeoutError('simulated')
            return 7
        self.assertEqual(await retry_read(read, attempts=2), 7)
        self.assertEqual(calls, 2)

    async def test_retry_is_bounded(self):
        calls = 0
        async def read():
            nonlocal calls
            calls += 1
            raise TimeoutError('simulated')
        with self.assertRaises(TimeoutError):
            await retry_read(read, attempts=2)
        self.assertEqual(calls, 2)

    async def test_retry_does_not_retry_validation_errors(self):
        calls = 0
        async def read():
            nonlocal calls
            calls += 1
            raise ValueError('bad input')
        with self.assertRaises(ValueError):
            await retry_read(read)
        self.assertEqual(calls, 1)

    async def test_bounded_map_preserves_order_and_limit(self):
        active = peak = 0
        async def read(value):
            nonlocal active, peak
            active += 1
            peak = max(peak, active)
            try:
                await asyncio.sleep(0)
                return value * 2
            finally:
                active -= 1
        self.assertEqual(await bounded_map(read, [3, 1, 2], limit=2), [6, 2, 4])
        self.assertLessEqual(peak, 2)
