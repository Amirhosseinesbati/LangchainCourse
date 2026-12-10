"""Student starting point. Implement the TODOs before looking at solution.py."""
from decimal import Decimal
from typing import Literal
from pydantic import BaseModel, ConfigDict, Field


class Invoice(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid")
    invoice_id: str | None
    currency: Literal["USD", "EUR"] | None
    total_minor_units: int | None = Field(ge=0)


def extract_invoice(text: str) -> Invoice:
    # TODO: Find the ID, currency and unambiguous final total.
    # Convert decimal USD/EUR totals to cents. Never substitute subtotal.
    raise NotImplementedError


def field_f1(expected, predicted):
    # TODO: Count correct, incorrect and missing non-null fields.
    raise NotImplementedError


if __name__ == "__main__":
    sample = "Invoice ID: D-01\nCurrency: USD\nTotal: 12.50"
    print(extract_invoice(sample))
