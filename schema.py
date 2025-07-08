from pydantic import BaseModel, Field
from typing import Optional, Any


# 创建一个 Pydantic 模型，用于请求体
class Item(BaseModel):
    text: str
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "text":"改地址周雅旋[3315]  17281409340  陕西省咸阳市杨陵区 陕西省咸阳市杨陵区田园酒店[3315]改成陕西省西安市杨凌农业示范区田园酒店"
                }
            ]
        }
    }
class LLMExtractAddr(BaseModel):
    text: str
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "text":"师 18547621186  内蒙古自治区赤峰市巴林右旗大板镇详细地址: 242县道巴林丽都6号楼楼下妈妈驿站"
                }
            ]
        }
    }
# 定义统一的响应格式
class ResponseModel(BaseModel):
    state: int
    msg: str
    data: Optional[Any] = None
