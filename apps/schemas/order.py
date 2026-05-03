from pydantic import BaseModel


class OrderCreate(BaseModel):
    product_id: str
    quantity : int



class OrderResponse(BaseModel):
    product_id: str
    price : float
    fee : float
    total : float
    status : str
    quantity : int

    model_config = {"from_attributes": True}
