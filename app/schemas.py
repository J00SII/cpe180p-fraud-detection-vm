from pydantic import BaseModel, Field, ConfigDict

class Transaction(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    Time: float
    V: list[float] = Field(min_length=28, max_length=28)
    Amount: float
