from urllib.request import Request
import addressrec
from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from schema import Item, ResponseModel
from loguru import logger

def warm_up():
    addressrec.run('王志超029-68216000新疆维吾尔自治区乌鲁木齐市沙依巴克区西虹东路463号', True, False)
    logger.info("warm up success")


warm_up()
app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 允许的域名
    allow_credentials=True,
    allow_methods=["*"],  # 允许的 HTTP 方法
    allow_headers=["*"],  # 允许的请求头
)


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    # 获取错误详情
    error_details = exc.errors()
    print(error_details)
    custom_error = {
        "state": 1024,
        "msg": str(error_details[0].get("msg")),
        "data": error_details,
    }
    return JSONResponse(status_code=400, content=custom_error)


@app.post("/extract_addr",tags=["地址提取"], description="")
def extract_addr(item: Item):
    text = item.text
    addr = addressrec.run(text, True, False)
    return ResponseModel(state=200, msg="ok", data=addr)


# 运行 FastAPI 应用


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=18000)
