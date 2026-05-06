from apps.models.order import Order
from apps.core.redis_client import redis_conn


def order_completed(order: Order):
    order.status = "completed"
    order.save()
    redis_conn.xadd("order_completed", order.dict(), "*")
