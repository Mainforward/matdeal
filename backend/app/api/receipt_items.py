
from uuid import UUID

from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session

from app.db.dependencies import get_db
from app.models import ReceiptItem, Receipt
from app.schemas.receipt_item import (
    ReceiptItemCreate,
    ReceiptItemResponse,
)

router = APIRouter(
    prefix="/receipts/{receipt_id}/items",
    tags=["receipt-items"],
)

@router.post("", response_model=ReceiptItemResponse, status_code=201)
def create_receipt_item(
    receipt_id: UUID,
    receipt_item: ReceiptItemCreate,
    db: Session = Depends(get_db),
):
    receipt = db.query(Receipt).filter(Receipt.id == receipt_id).first()
    
    if not receipt:
        raise HTTPException(status_code=404, detail="Receipt not found")

    item = ReceiptItem(
        receipt_id=receipt_id,
        **item_data.model_dump(),
    )

    db.add(item)
    db.commit()
    db.refresh(item)

    return ReceiptItemResponse(
        id=item.id,
        receipt_id=item.receipt_id,
        line_number=item.line_number,
        raw_name=item.raw_name,
        quantity=item.quantity,
        unit=item.unit,
        unit_price=item.unit_price,
        total_price=item.total_price,
        product_id=item.product_id,
    )

@router.get("", response_model=list[ReceiptItemResponse])
def get_receipt_items(
    receipt_id: UUID,
    db: Session = Depends(get_db),
):
    receipt = db.query(ReceiptItem).filter(
        Receipt.id == receipt_id
    ).first()
    
    if receipt is None:
        raise HTTPException(
            status_code=404,
            detail="Receipt not found",
        )
    
    items = (
        db.query(ReceiptItem)
        .filter(ReceiptItem.receipt_id == receipt_id)
        .order_by(ReceiptItem.line_number.asc())
        .all()
    )
    return [
        ReceiptItemResponse(
            id=item.id,
            receipt_id=item.receipt_id,
            line_number=item.line_number,
            raw_name=item.raw_name,
            quantity=item.quantity,
            unit=item.unit,
            unit_price=item.unit_price,
            total_price=item.total_price,
            product_id=item.product_id,
        )
        for item in items
    ]
