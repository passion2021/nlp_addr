import json

import addressrec
import pandas as pd
import html

'''
邮件号                                         9805335973398
查询时间                                  2025-03-03 10:51:07
发送内容    wxy&#91;2803&#93;\n17284231012\n上海市上海市浦东新区 上海立...
处理结果    未知指令，已经提交客服处理，请耐心等待。原文内容【\nwxy&#91;2803&#93;\n...
Name: 0, dtype: object
'''


def fix_html_entities(text):
    return html.unescape(str(text))


def view_data_2(df):
    for index, row in df.iterrows():
        content = row['发送内容']
        print(content)
        # print(content,end='\n')
        nlp_extract_addr(content)
        print()


def view_data_3(df):
    for index, row in df.iterrows():
        content = row['收件人地址']
        print(content)
        # print(content,end='\n')
        nlp_extract_addr(content)
        print()


def view_data_4(df):
    for index, row in df.iterrows():
        content = row.iloc[0]
        print(content)
        print(nlp_extract_addr(content))
        print()
        break


def nlp_extract_addr(content: str):
    # addressrec.run(text, town_village, town_village)
    # "text":"王志超029-68216000新疆维吾尔自治区乌鲁木齐市沙依巴克区西虹东路463号",
    # "town_village": True, //可不传默认True 指定参数town_village(bool)，可获取乡镇、村、社区两级详细地名
    # "change2new": False //可不传默认True 指定参数change2new(bool)可自动将旧地址转换为新地址
    return addressrec.run(content, True, False)


def main():
    data_list = []
    for index, row in df.head(20).iterrows():
        content = row['发送内容']
        ems_num = row['邮件号']
        result = row['处理结果']
        print("原始数据:\n", content)
        parse_data = nlp_extract_addr(content)
        print('提取数据:\n', parse_data)
        data_list.append(parse_data)
        print()
    with open('script/2.json', 'w', encoding='utf-8') as f:
        json.dump(data_list, f, ensure_ascii=False, indent=4)


if __name__ == '__main__':
    # 读取Excel文件
    file_path = r"E:\ems_extract_addr\data\4.xlsx"
    df = pd.read_excel(file_path)
    view_data_4(df)
