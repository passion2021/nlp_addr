import json
import time

from libs.easy_llm import *


def parse_llm_tsv(llm_output: str) -> dict:
    """
    解析 LLM 返回的 TSV 格式字符串为结构化 JSON。

    :param llm_output: LLM 返回的字符串
    :return: dict 格式，包含 userName, tel, addressDetail, province, city, county
    """
    # 定义字段顺序
    fields = ["userName", "tel", "addressDetail", "province", "city", "county"]

    # 清理字符串：去除#、空格、换行等
    llm_output = llm_output.strip()
    llm_output = llm_output.replace('\r\n', '\n').replace('\r', '\n')
    lines = [line.strip() for line in llm_output.split('\n') if line.strip()]

    # 尝试找到含有字段的行
    content_line = ""
    for line in lines:
        # 简单判断是否是数据行：包含至少两个字段的tab分隔
        if line.count('\t') >= 1:
            content_line = line
            break

    # 如果没找到就返回全空
    if not content_line:
        return {key: "" for key in fields}

    # 分割字段
    parts = content_line.split('\t')

    # 保证字段数量
    if len(parts) < len(fields):
        parts += [""] * (len(fields) - len(parts))
    elif len(parts) > len(fields):
        parts = parts[:len(fields)]

    # 生成字典
    result = {field: value.strip() for field, value in zip(fields, parts)}

    return result


prompt = '''
# 任务说明
将以下地址解析为TSV格式，仅返回一行数据，字段之间用制表符(\t)分隔，

# 字段说明：
地址内容中包含的字段是有顺序的，人名通常在最前。
userName: 收件人姓名（可能是乱码、或者英文名、或者1位或者4位中文名）
tel: 手机号
addressDetail: 包含乡镇/街道的详细地址，不包括省市区
province: 省/直辖市/港澳台
city: 地级行政区
county: 县级行政区

# 地址内容
{addr}
'''
prompt_human_name = '''
# 任务说明
提取如下地址信息中的人名信息，人名通常在最前。
如果提取不到人名信息，则返回空字符串。
# 地址内容
{addr}
'''
output_human_name = '''
# 回复格式
不要返回多余的内容(解释、说明等)，未提取到的字段给空字符串
'''

output = '''
# 回复格式
按照以下固定顺序输出，不要返回多余的内容(解释、说明等)，未提取到的字段给空字符串：
userName\ttel\tddressDetail\tprovince\tcity\tcounty
'''
text = '师 18547621186  内蒙古自治区赤峰市巴林右旗大板镇详细地址: 242县道巴林丽都6号楼楼下妈妈驿站'

start_time = time.time()
llm_resp = ''
for chunk in qwen2_5_14b.stream([{'role': 'user', 'content': prompt_human_name.format(addr=text) + output_human_name}]):
    llm_resp += chunk
    print(chunk, end='')
print()
end_time = time.time()
print(json.dumps(parse_llm_tsv(llm_resp), ensure_ascii=False, indent=4))
print(f"耗时：{end_time - start_time}")
