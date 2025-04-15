from pydantic import BaseModel
from typing import Optional, Any


# 创建一个 Pydantic 模型，用于请求体
class Item(BaseModel):
    text: str


# 定义统一的响应格式
class ResponseModel(BaseModel):
    state: int
    msg: str
    data: Optional[Any] = None
