from io import StringIO
import json
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import html
import re


def count_columns(df, col_name):
    # 统计指令出现次数
    instruct_counts = df[col_name].value_counts()
    # 创建一个字典，用于存储每个指令的数量
    instruct_dict = instruct_counts.to_dict()
    # 转换为 JSON 格式并输出
    instruct_json = json.dumps(instruct_dict, ensure_ascii=False, indent=4)
    print(instruct_json)
    print(f'数据类别：{len(instruct_dict.keys())}')


def draw_col_distribution(df, col_name, top_n=20):
    # 清理数据：去掉缺失值
    df_cleaned = df.dropna(subset=[col_name])

    # 统计各个类别的数量
    instruct_counts = df_cleaned[col_name].value_counts()

    # 只保留前 N 个最多的类别
    instruct_counts = instruct_counts.head(top_n)

    # 设置中文字体和样式
    plt.rcParams['font.sans-serif'] = ['Microsoft YaHei']
    plt.rcParams['axes.unicode_minus'] = False

    # 画图
    plt.figure(figsize=(10, 6))
    sns.barplot(
        x=instruct_counts.values,
        y=instruct_counts.index,
        hue=instruct_counts.index,  # 将 y 赋给 hue
        palette='Blues_d',
        dodge=False,
        legend=False  # 关闭图例
    )

    # 添加每个柱子的数值标签
    for i, (value, name) in enumerate(zip(instruct_counts.values, instruct_counts.index)):
        plt.text(value + 5, i, str(value), va='center', fontsize=10)

    plt.title(f'前 {top_n} 指令类型样本数量分布')
    plt.xlabel('样本数量')
    plt.ylabel('指令类别')
    plt.tight_layout()
    plt.show()


def clean_dataframe(df: pd.DataFrame, save_path: str, encoding: str = 'utf-8-sig') -> pd.DataFrame:
    """
    清洗 DataFrame：去除重复行并保存到新文件。

    参数：
    - df: 原始 DataFrame
    - save_path: 清洗后 CSV 文件保存路径
    - encoding: 文件编码，默认为 'utf-8-sig' 兼容 Excel

    返回：
    - 清洗后的 DataFrame
    """
    original_len = len(df)
    df_cleaned = df.drop_duplicates()
    cleaned_len = len(df_cleaned)

    print(f"📊 原始行数: {original_len}")
    print(f"✅ 清洗后行数: {cleaned_len}")
    print(f"🧹 去除重复数量: {original_len - cleaned_len}")

    df_cleaned.to_csv(save_path, index=False, encoding=encoding)
    print(f"💾 已保存至: {save_path}")

    return df_cleaned


def view_dataframe(df: pd.DataFrame) -> None:
    # 查看总行数
    print(f"\n📊 数据总行数为: {len(df)}")
    # 查看缺失值
    print("\n📉 缺失值统计：")
    print(df.isnull().sum())
    # 查看重复值
    print("\n🔄 重复值统计（完全相同的行）：")
    print(df.duplicated().sum())
    # 查看字段统计信息（包括非空计数，唯一值数量等）
    print("\n📊 字段统计信息：")
    print(df.describe(include='all'))


def view_head_type_data(df: pd.DataFrame, view_type: str = None, max_print: int = 20, ) -> None:
    """查看指定类型的数据"""
    count = 0
    for index, row in df.iterrows():
        row_dict = row.to_dict()
        instruct = row_dict.get('指令')
        send_content = row_dict.get('发送内容')
        result = row_dict.get('处理结果')
        if instruct == view_type:
            count += 1
            if count > max_print:
                break
            print(
                f"第 {index + 1} 行: {json.dumps({'指令': instruct, '发送内容': send_content, '处理结果': result}, ensure_ascii=False, indent=4)}")


def get_all_instruct(df: pd.DataFrame) -> list:
    """统计所有指令"""
    instruct_list = []
    for index, row in df.iterrows():
        instruct = row['指令']
        if instruct not in instruct_list:
            instruct_list.append(instruct)
    return instruct_list


def read_csv_to_dataframe(file_path: str, encoding: str = 'gbk') -> pd.DataFrame:
    # 宽容读取文件内容
    with open(file_path, 'r', encoding=encoding, errors='replace') as f:
        content = f.read()
    # 读取为 DataFrame
    temp_file = StringIO(content)
    return pd.read_csv(temp_file)


def clean_text(text):
    """去掉头尾空白 + 把中间所有乱七八糟的空白字符都统一成一个空格"""
    if isinstance(text, str):  # 确保 text 是字符串类型
        text = html.unescape(text)  # 解码 HTML 实体
        # 使用正则去除多余空白字符
        return re.sub(r'\s+', ' ', text).strip()
    return ''  # 如果不是字符串，返回空字符串
