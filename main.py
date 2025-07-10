import json
import traceback
from libs import addressrec
from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from schema import Item, ResponseModel, LLMExtractAddr
from loguru import logger
import os
from fastapi import Request
from fastapi.responses import JSONResponse
from fastapi.openapi.docs import (
    get_swagger_ui_html,
)
from fastapi.staticfiles import StaticFiles
from settings import BASE_URL, LOG_DIR
from llm import llm_extract, load_model, llm_extract_human_name


def warm_up():
    addressrec.run('王志超029-68216000新疆维吾尔自治区乌鲁木齐市沙依巴克区西虹东路463号', True, False)
    load_model()
    logger.info("warm up success")


warm_up()


async def global_exception_handler(request, exc):
    exc_info = f'{type(exc).__name__}: {str(exc)}'
    logger.error(f"\n{exc_info}\n{request.url} {request.method}\n{traceback.format_exc()}")
    return JSONResponse(status_code=500, content={"state": 500, "msg": "Server Error",
                                                  "data": {"error": exc_info}})


async def validation_exception_handler(request: Request, exc: RequestValidationError):
    # 获取错误详情
    error_details = exc.errors()

    # 获取异常堆栈信息
    stack_trace = traceback.format_exc()
    # 将堆栈信息与错误一起记录
    custom_error = {
        "state": 400,
        "msg": str(error_details[0].get("msg")),
        "data": error_details,
    }
    # 记录日志
    logger.error(f"{json.dumps(custom_error)}\n{stack_trace}")
    # 返回自定义的错误响应
    return JSONResponse(status_code=400, content=custom_error)


exception_handlers = {
    Exception: global_exception_handler,
    RequestValidationError: validation_exception_handler
}

app = FastAPI(
    docs_url=None,
    exception_handlers=exception_handlers
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 允许的域名
    allow_credentials=True,
    allow_methods=["*"],  # 允许的 HTTP 方法
    allow_headers=["*"],  # 允许的请求头
)
static_dir = os.path.join(BASE_URL, 'static')
app.mount("/static", StaticFiles(directory=static_dir), name="static")


@app.get("/docs", include_in_schema=False)
async def custom_swagger_ui_html():
    return get_swagger_ui_html(
        openapi_url=app.openapi_url,
        title="Custom Swagger UI",
        swagger_js_url="/static/swagger-ui-bundle.js",
        swagger_css_url="/static/swagger-ui.css"
    )


# 配置 loguru 的日志输出
logger.add(f"{LOG_DIR}/app.log", rotation="1 week", retention="1 month", compression="zip")


@app.post("/llm_nlp_extract_addr", tags=["nlp+llm混合地址提取"], description="")
def extract_addr(item: LLMExtractAddr):
    text = item.text
    addr = addressrec.run(text, True, False)
    human_name = llm_extract_human_name(text)
    if human_name:
        addr["name"] = human_name
    return ResponseModel(state=200, msg="ok", data=addr)


@app.post("/llm_extract_addr", tags=["llm地址提取-慢速"], description="")
def extract_addr(item: LLMExtractAddr):
    text = item.text
    addr = llm_extract(text)
    return ResponseModel(state=200, msg="ok", data=addr)


@app.post("/extract_addr", tags=["地址提取"], description="")
def extract_addr(item: Item):
    text = item.text
    addr = addressrec.run(text, True, False)
    return ResponseModel(state=200, msg="ok", data=addr)


# 运行 FastAPI 应用
if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=18001)
