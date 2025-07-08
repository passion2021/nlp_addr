from utils.data import read_csv_to_dataframe,view_dataframe

csv_path = r'E:\nlp_addr\data\撤单清洗后.csv'

df = read_csv_to_dataframe(csv_path, encoding='utf-8-sig')

for  row in df['清洗后内容'].tolist():
    print(row)