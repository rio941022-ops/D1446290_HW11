# HW11 | 姓名：王若宇 | 學號：D1446290 | 第三題
# 測試一的原始資料：依固定公式建立；測試二只調整題目測試表指定的項目。
records = [
    {"id": f"{student_id}-R1", "visits": 40+S, "raw_orders": str(4+S%3)},
    {"id": f"{student_id}-R2", "visits": 20+S, "raw_orders": "0"},
    {"id": f"{student_id}-R3", "visits": 30+S, "raw_orders": ""},
    {"id": f"{student_id}-R4", "visits": 10+S, "raw_orders": None},
    {"id": f"{student_id}-R5", "visits": 10+S, "raw_orders": "-1"},
    {"id": f"{student_id}-R6", "visits": 2,    "raw_orders": "3"},
    {"id": f"{student_id}-R7", "visits": 0,    "raw_orders": "0"},
    {"id": f"{student_id}-R8", "visits": 10+S, "raw_orders": "2.5"},
    
    {"id": f"{student_id}-R9", "visits": 10+S, "raw_orders": str(2+S%2)},
]
for record in records:
    print(record)


print("學號", student_id, "測試一", "R6設定", records[5])
# 作答格：每次重跑都從零統計。
counts = {"有效": 0, "缺漏": 0, "格式錯誤": 0, "範圍錯誤": 0}
total_visits = 0
total_orders = 0
# TODO：for、is None、try/except ValueError、範圍檢查、逐筆輸出。
# TODO：四類筆數、有效總人次、有效總兌換、加總轉換率。

for record in records:
    record_id = record["id"]
    visits = record["visits"]
    raw_orders = record["raw_orders"]

    if raw_orders is None:
        status = "缺漏"
        orders = None
        conversion = None

    else:
        try:
            orders = int(raw_orders)

        except ValueError:
            status = "格式錯誤"
            orders = None
            conversion = None

        else:
            if orders < 0 or orders > visits:
                status = "範圍錯誤"
                conversion = None

            else:
                status = "有效"
                total_visits += visits
                total_orders += orders

                if visits == 0:
                    conversion = None
                else:
                    conversion = orders / visits

    counts[status] += 1

    print(record_id, status,
          "有效兌換數：", orders,
          "單筆轉換率：", conversion)

print("\n===== 最終統計 =====")
print("分類統計：", counts)
print("有效總到站人次：", total_visits)
print("總兌換次數：", total_orders)

if total_visits > 0:
    print("加總轉換率：", total_orders / total_visits)
else:
    print("加總轉換率：", None)


#測試二
records[5]["visits"] = 3
print("學號", student_id, "測試二", "R6設定", records[5])
# TODO：貼上測試一的完整解題流程，執行並保留輸出。


counts = {"有效": 0, "缺漏": 0, "格式錯誤": 0, "範圍錯誤": 0}
total_visits = 0
total_orders = 0

for record in records:
    record_id = record["id"]
    visits = record["visits"]
    raw_orders = record["raw_orders"]

    if raw_orders is None:
        status = "缺漏"
        orders = None
        conversion = None
    else:
        try:
            orders = int(raw_orders)
        except ValueError:
            status = "格式錯誤"
            orders = None
            conversion = None
        else:
            if orders < 0 or orders > visits:
                status = "範圍錯誤"
                conversion = None
            else:
                status = "有效"
                total_visits += visits
                total_orders += orders

                if visits == 0:
                    conversion = None
                else:
                    conversion = orders / visits

    counts[status] += 1

    print(record_id, status,
          "有效兌換數：", orders,
          "單筆轉換率：", conversion)

print("\n===== 最終統計 =====")
print("分類統計：", counts)
print("有效總到站人次：", total_visits)
print("總兌換次數：", total_orders)

if total_visits > 0:
    print("加總轉換率：", total_orders / total_visits)
else:
    print("加總轉換率：", None)
