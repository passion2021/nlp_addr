from typing import Any, Union
import re
from libs.easy_llm import *
from libs.easy_llm import MsgList
from libs.easy_llm.utils.extract_tools import json_parse_dirty


def load_model(model: str = "qwen2.5:14b"):
    resp = ''
    for chunk in qwen2_5_14b.stream([{'role': 'user', 'content': '你好'}]):
        resp += chunk


def llm_extract_human_name(text: str) -> Union[str, None]:
    prompt_human_name = '''
    # 任务说明
    提取以下地址中的人名。

    # 提取规则
    只提取一个人名。
    人名通常在最前。
    人名包括中文名、英文名。

    # 地址内容
    {addr}

    # 回复格式
    直接回复提取到的人名字符串，不超过10个字符。不要解释，不要返回JSON，不要输出多余内容。未提取到请直接返回空字符串。
    '''

    messages = MsgList(HumanMsg(content=prompt_human_name.format(addr=text)))

    output = ''
    for i in qwen2_5_14b.stream(messages.to_json()):
        output += i
    # 清洗输出
    clean_output = output
    clean_output = output.strip().replace('\n', '').replace('\r', '').strip('\'"')
    clean_output = re.sub(r'[^\u4e00-\u9fa5a-zA-Z]', '', clean_output)  # 只保留中英文

    # 如果为空则返回 None
    if not clean_output:
        return None

    return clean_output[:10]


def llm_extract(text: str) -> dict[str, Any] | None:
    prompt = '''
# 任务说明
将以下地址解析为json格式

# 字段说明：
地址内容中包含的字段是有顺序的，人名通常在最前。
userName: 收件人姓名（可能是乱码、或者英文名、或者1位或者4位中文名）
tel: 手机号
addressDetail: 包含乡镇/街道的详细地址，不包括省市区
province: 省/直辖市/港澳台
city: 地级行政区
county: 县级行政区

地址内容如下：
{text}
'''
    output = '''
# 回复要求
只回复一个json字典，不要回复多余内容。
# 回复示例
 {
    "userName": "xxx",
    "tel": "xxx",
    "addressDetail": "xxx",
    "province": "xxx",
    "city": "xxx",
    "county": "xxx",
  }
'''

    messages = MsgList(HumanMsg(content=prompt.format(text=text) + output))
    llm_resp = ''
    for chunk in qwen2_5_14b.stream(messages.to_json()):
        llm_resp += chunk

    return json_parse_dirty(llm_resp)
