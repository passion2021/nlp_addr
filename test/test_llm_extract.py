from libs.easy_llm import *
from libs.easy_llm import MsgList
from libs.easy_llm.utils.extract_tools import json_parse_dirty
import time
text = '''asdasdas  18547621186所在地区: 内蒙古自治区赤峰市巴林右旗大板镇详细地址: 242县道巴林丽都6号楼楼下妈妈驿站"'''
text2 = '''师 18547621186  内蒙古自治区赤峰市巴林右旗大板镇详细地址: 242县道巴林丽都6号楼楼下妈妈驿站'''
output = '''
# 回复要求
只回复一个json字典，不要回复多余内容。
# 回复示例
{"addr":xxx}
'''
output2 = '''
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
prompt = '''
将以下地址解析为TSV格式，仅返回一行数据，字段之间用制表符(\t)分隔，
按照以下固定顺序输出，不要返回多余的内容(解释、说明等)，未提取到的字段给空字符串：
userName tel addressDetail province city county

字段说明：
userName: 收件人姓名
tel: 手机号
addressDetail: 包含乡镇/街道的详细地址，不包括省市区
province: 省/直辖市/港澳台
city: 地级行政区
county: 县级行政区

地址内容如下：
${text}
'''
prompt_normal = '''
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

# 手机号 姓名
print('用户输入：')
print(text)
messages = MsgList(HumanMsg(content=prompt_normal.format(text=text)+output2))
print('llm回复：')
print(messages.to_json())
start_time = time.time()
output = ''
for i in qwen2_5_14b.stream(messages.to_json()):
    output += i
    print(i, end='')
print()
dict_data = json_parse_dirty(output)
print('从llm回复的str中提取出json：\n', dict_data)
end_time = time.time()
print(f"耗时：{end_time - start_time}")