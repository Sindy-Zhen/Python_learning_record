filename1 = "data/daily_temps_california_2024.csv"
filename2 = "data/online_store_2024.json"

# with open(filename2) as tst:
#     reader = tst.read()
#     print(reader)
# # 看起来像是字典和列表，但实际上是纯文本文件
# # 于是python贴心地设计了库

import json

with open(filename2) as f:
    reader_json = json.load(f)
#     print(reader_json)
# with open("new_online_store_2024","w") as g:
#     json.dump(reader_json,g,indent=4) 
#     # 按照python格式排版整齐，生成纯正python字典(虽然这里原版已经比较整齐)
    #for mon_dict in reader_json["monthly_data"]:
    # month = mon_dict["month"]
    # sale = mon_dict["sales_usd"]
    # visitor = mon_dict["visitors"]

    #     months.append(month)
    #     sales.append(sale)
    #     visitors.append(visitor)
    # print(months)
    # print(sales)
    # print(visitors)



import csv

with open(filename1) as f:
    reader_csv = csv.reader(f)  
    # 得到一个可迭代对象，每次迭代得到一个列表
    header = next(reader_csv)    # 读掉表头

    # 提取日期，最高最低气温
    highs, lows, dates = [], [], []
    for row in reader_csv:
        date = row[0]
        high = float(row[2])  # 读的是浮点型数据，转化为float
        low = float(row[3])
        
        dates.append(date)
        highs.append(high)
        lows.append(low)

