from pydantic import BaseModel, Field
from typing import List

class ReviewRequest(BaseModel):
    reviews: List[str] = Field(..., min_items=1)

    @classmethod
    def validate_reviews(cls, values):
        if not values["reviews"]:
            raise ValueError("Reviews list cannot be empty")
        return values
