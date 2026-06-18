from fastapi import FastAPI

# 1. สร้างอินสแตนซ์ของ FastAPI
app = FastAPI()

# 2. สร้าง Endpoint แรก (หน้าแรก)
@app.get("/")
def read_root():
    return {"message": "ยินดีต้อนรับสู่ API แรกของคุณบน Windows 11!"}

# 3. สร้าง Endpoint สำหรับดึงข้อมูลสินค้าตาม ID
@app.get("/items/{item_id}")
def read_item(item_id: int, q: str = None):
    return {"item_id": item_id, "search_query": q, "status": "ดึงข้อมูลสำเร็จ"}