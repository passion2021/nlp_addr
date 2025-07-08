import addressrec
from utils.data import read_csv_to_dataframe
from utils.data import clean_text
import pandas as pd
def nlp_extract_addr(content: str):
    # addressrec.run(text, town_village, town_village)
    # "text":"王志超029-68216000新疆维吾尔自治区乌鲁木齐市沙依巴克区西虹东路463号",
    # "town_village": True, //可不传默认True 指定参数town_village(bool)，可获取乡镇、村、社区两级详细地名
    # "change2new": False //可不传默认True 指定参数change2new(bool)可自动将旧地址转换为新地址
    return addressrec.run(content, True, False)


file_path= r'E:\nlp_addr\data\邮政_clean.csv'
df = read_csv_to_dataframe(file_path, encoding='utf-8-sig')
chedan = df[df['指令'] == '撤单']

# 输出原始行号 + 清洗内容（去重）
seen_texts = set()
deduped_rows = []

# 去重并收集数据
for index, row in chedan.iterrows():
    cleaned = clean_text(row['发送内容'])
    if cleaned not in seen_texts:
        seen_texts.add(cleaned)
        deduped_rows.append({
            '原始索引': index,
            '发送内容': cleaned,
            '处理结果': row['处理结果']
        })

# 转为 DataFrame
deduped_df = pd.DataFrame(deduped_rows)
# 保存到新的 CSV 文件
output_path = r'E:\nlp_addr\data\撤单去重.csv'
deduped_df.to_csv(output_path, index=False, encoding='utf-8-sig')

print(f"共保存去重后样本 {len(deduped_df)} 条至 {output_path}")