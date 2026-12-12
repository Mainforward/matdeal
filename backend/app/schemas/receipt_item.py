
from decimal import Decimal
from uuid import UUID

from pydantic import BaseModel, Field

class ReceiptItemCreate(BaseModel):
    line_number: int | None = Field(default=None, ge=1)
    raw_name: str = Field(min_length=1, max_length=500)
    quantity: Decimal | None = Field(default=None, gt=0)
    unit: str | None = Field(default=None, max_length=30)
    unit_price: Decimal | None = Field(default=None, ge=0)
    total_price: Decimal | None = Field(default=None, ge=0)

class ReceiptItemResponse(BaseModel):
    id: UUID
    receipt_id: UUID
    line_number: int | None
    raw_name: str
    quantity: Decimal | None
    unit: str | None
    unit_price: Decimal | None
    total_price: Decimal | None
    product_id: UUID | None
