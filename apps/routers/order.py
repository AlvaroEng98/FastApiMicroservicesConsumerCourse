from typing import List

from starlette.requests import Request
from fastapi import APIRouter, status
from apps.models.order import Order
from apps.schemas.order import OrderResponse
from fastapi.background import BackgroundTasks
import requests,time
from apps.utils.order import order_completed
router = APIRouter(prefix="/orders",tags=["product"])


@router.get("/all", response_model=List[OrderResponse])
async def get_all_orders():
        pks = list(Order.all_pks())
        return [Order.get(pk) for pk in pks]


@router.get("/{product_id}", response_model=OrderResponse)
async def get_order_by_id(product_id: str):
    return Order.get(product_id)


@router.post("/create")
async def create_order(request: Request, backround_task: BackgroundTasks):

    body = await request.json()

    req = requests.get("http://localhost:8000/products/%s" % body["id"])
    producto = req.json()

    order = Order(
        product_id=body["id"],
        price=producto["price"],
        fee=0.2 * producto["price"],
        total = 1.2 * producto["price"],
        quantity=producto["quantity"],
        status="pending",
    )
    order.save()

    backround_task.add_task(order_completed,order)

    return order

@router.patch("/{product_id}", response_model=OrderResponse)
def update_order_status(product_id: str):
    order = Order.get(product_id)
    order.status = "completed"
    order.save()
    return order

