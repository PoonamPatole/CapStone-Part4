from pydantic import BaseModel
from typing import Literal


class MatchInsight(BaseModel):
    match_summary: str

    winning_team: str

    match_type: Literal[
        "League",
        "Playoff",
        "Qualifier",
        "Eliminator",
        "Final"
    ]

    performance: Literal[
        "Excellent",
        "Good",
        "Average",
        "Poor"
    ]