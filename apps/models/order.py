from redis_om import HashModel
from apps.core.redis_client import redis_conn

class Order(HashModel, index=True):
    product_id: str
    price : float
    fee : float
    total : float
    status : str
    quantity : int

    class Meta:
        database = redis_conn
