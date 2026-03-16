import uuid
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from AICustomerService.order_handle import process_chain

def random_generate_id():
    print(uuid.uuid4(),'uuid.uuid4()')
    return str(uuid.uuid4())




app = FastAPI(title="电商客服系统")
# 配置 CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 允许所有域名跨域，开发阶段可以这么写。生产环境建议改成具体的前端地址，如["http://127.0.0.1:5500"]
    allow_credentials=True,
    allow_methods=["*"],  # 允许所有方法 (GET, POST, PUT, DELETE 等)
    allow_headers=["*"],  # 允许所有请求头
)

class Feedback(BaseModel):
    """用户反馈"""
    content: str
    user_id: str = "anonymous"

# 登陆接口
@app.post("/api/login")
async def login(username: str, password: str):
    if username == "admin" and password == "123456":
        return {
            "message": "登陆成功",
            "status_code":200,
            "result":{
                "token":uuid.uuid4(),
            }
        }
    else:
        raise HTTPException(status_code=401, detail="用户名或密码错误")

"""获取订单信息列表接口"""
@app.get("/api/progress/list")
async def progress_list():
    result = [
        {
            "order_id": f'ORD{random_generate_id()}',
            "order_time": "2022-09-01 12:00:00",
        },
        {
            "order_id": f'ORD{random_generate_id()}',
            "order_time": "2023-09-01 12:00:00",

        }
    ]
    if not result:
        raise HTTPException(status_code=500, detail="获取订单信息列表失败")

    return {
        "message": "获取订单信息列表成功",
        "status_code":200,
        "result":result,
    }




"""用户反馈接口"""
@app.post("/api/progress/feedback")
async def progress_feedback(feedback: Feedback):
    result = process_chain.invoke(feedback.content)
    if not result:
        raise HTTPException(status_code=500, detail="反馈失败")

    return {
        "message": "反馈成功",
        "status_code":200,
        "result":result
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)





