from pydantic import BaseModel, ConfigDict


class PortfolioCreate(BaseModel):
    name: str


class PortfolioPublic(BaseModel):
    id: int
    name: str
    user_id: int

    model_config = ConfigDict(from_attributes=True)


class PortfolioUpdate(BaseModel):
    name: str
