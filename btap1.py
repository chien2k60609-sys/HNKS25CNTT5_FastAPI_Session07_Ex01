from fastapi import FastAPI,HTTPException
from pydantic import BaseModel

app = FastAPI()

orders_db = [
    {
        "id": 1,
        "customer_name": "Nguyen Van A",
        "total_amount": 1500000.0,
        "profit_margin": 0.25,
        "supplier_id": "SUP_DELL_01"
    },
    {
        "id": 2,
        "customer_name": "Tran Thi B",
        "total_amount": 350000.0,
        "profit_margin": 0.30,
        "supplier_id": "SUP_LOGI_02"
    }
]

class OrderInternal(BaseModel):
    id: int
    customer_name: str
    total_amount: float
    profit_margin: float
    supplier_id: str

@app.get("/orders/{order_id}")
def get_order_detail(order_id: int):
    for order in orders_db:
        if order["id"] == order_id:
            return order 
    raise HTTPException(status_code=404, detail="Order not found")

# Không tuân thủ chuẩn RESTful: Trả về 200 OK thay vì 404 Not Found khi không tìm thấy đơn hàng.
# Lỗi bảo mật: Trả về các trường nhạy cảm profit_margin và supplier_id thay vì chỉ trả dữ liệu được phép hiển thị.