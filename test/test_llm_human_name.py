import re
from typing import Any, Union
from libs.easy_llm import *


def llm_extract_human_name(text: str) -> Union[str, None]:
    prompt_human_name = '''
    # 任务说明
    提取以下地址中的人名。
    
    # 提取规则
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


if __name__ == '__main__':
    bad_case = [
        '收货人:东东手机号码:17603633692所在地区:黑龙江省 哈尔滨市 南冈区 主铺详细地址:恒大珺庭8号楼二单元501室',
        '师 18547621186  内蒙古自治区赤峰市巴林右旗大板镇详细地址: 242县道巴林丽都6号楼楼下妈妈驿站',
        '王八蛋 18547621186  内蒙古自治区赤峰市巴林右旗大板镇详细地址: 242县道巴林丽都6号楼楼下妈妈驿站',
        '李先生 18547621186  内蒙古自治区赤峰市巴林右旗大板镇详细地址: 242县道巴林丽都6号楼楼下妈妈驿站',
        'yoyoyoyo 18547621186  内蒙古自治区赤峰市巴林右旗大板镇详细地址: 242县道巴林丽都6号楼楼下妈妈驿站',
        'jackson 18547621186  内蒙古自治区赤峰市巴林右旗大板镇详细地址: 242县道巴林丽都6号楼楼下妈妈驿站',
        'asdasdas  18547621186所在地区: 内蒙古自治区赤峰市巴林右旗大板镇详细地址: 242县道巴林丽都6号楼楼下妈妈驿站"',
        '改地址周悦 18376846276 广西壮族自治区南宁市横州市 横州国际商贸城长荣不锈钢处',
        '催件杨浩[5699]19500008600 浙江省杭州市临安区 农林大路2559号浙江警察学院临安校区菜鸟驿站(浙江警察学院临安校区)[5699]显示签收客户反馈未收到，24小时内提供有效签收凭证，逾期未处理视作虚假签收记账'
    ]
    for i in bad_case:
        print(llm_extract_human_name(i))
