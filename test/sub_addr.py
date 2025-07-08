import re
import pandas as pd
from utils.data import read_csv_to_dataframe, clean_text
import addressrec

file_path = r'E:\nlp_addr\data\撤单去重.csv'
df = read_csv_to_dataframe(file_path, encoding='utf-8-sig')

cleaned_intents = []
# 人名识别错误
# 将意图信息当作detail直接清洗掉了

# 上传的数据 -> 两个部分 -> 快递地址信息（省市区 详细地址 手机号 人名） + 业务意图信息

for index, row in df.iterrows():
    content = row['发送内容']
    addr_info = addressrec.run(content, True, False)
    # print(addr_info)
    # 移除 phone、name
    if addr_info.get('phone'):
        # print(content)
        content = content.replace(addr_info['phone'], '')
        # print(content)
    if addr_info.get('name'):
        # print(content)
        content = content.replace(addr_info['name'], '')
        # print(content)
    # 移除地址信息（省、市、区、详细地址等）
    for key in ['province', 'city', 'county', 'town', 'village']:
        if addr_info.get(key):
            content = content.replace(addr_info[key], '')

    # 移除中括号中的可能是订单号、取件码等内容
    content = re.sub(r'\[[^\]]*\]', '', content)
    content = clean_text(content)
    print('result:', content)
    cleaned_intents.append(content)
# 这里需要去重，保存到新的文件
df['清洗后内容'] = cleaned_intents
df = df.drop_duplicates(subset=['清洗后内容'])

# 可选择保存或查看前几条
df.to_csv(r'E:\nlp_addr\data\撤单清洗后.csv', index=False, encoding='utf-8-sig')
