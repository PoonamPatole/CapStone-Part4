from pydantic import BaseModel
from typing import Literal

class TicketSchema(BaseModel):
    category: Literal[
        "Wrong Product",
        "Damaged Product",
        "Missing Item",
        "Refund",
        "Payment",
        "Delivery",
        "Cancellation",
        "Tracking",
        "Address Update",
        "Quality Issue"
    ]

    urgency: Literal[
        "Low",
        "Medium",
        "High"
    ]

    summary: str