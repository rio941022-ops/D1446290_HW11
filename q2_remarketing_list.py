# 作業編號：HW11 | 姓名：王若宇 | 學號：D1446290
# 測試一
BUDGET = 100 + S
MAX_SENDS = 3
candidates = [
    {"id": f"{student_id}-A", "cost": BUDGET//2,          "unsubscribed": False},
    {"id": f"{student_id}-A", "cost": BUDGET//2,          "unsubscribed": False},
    {"id": f"{student_id}-B", "cost": 1,                  "unsubscribed": True},
    {"id": f"{student_id}-C", "cost": BUDGET+1,           "unsubscribed": False},
    {"id": f"{student_id}-D", "cost": BUDGET-BUDGET//2,   "unsubscribed": False},
    {"id": f"{student_id}-E", "cost": 0,                  "unsubscribed": False},
    {"id": f"{student_id}-F", "cost": 1,                  "unsubscribed": False},
    {"id": f"{student_id}-G", "cost": 0,                  "unsubscribed": False},
]
print("預算", BUDGET, "人數上限", MAX_SENDS)
for number, person in enumerate(candidates, start=1):
    print(number, person)


print("學號：", student_id, "測試一")
remaining = BUDGET
sent_ids = []
i = 0
checked = 0

while i < len(candidates):

    if len(sent_ids) >= MAX_SENDS:
        break

    person = candidates[i]
    person_id = person["id"]
    cost = person["cost"]
    unsubscribed = person["unsubscribed"]

    checked += 1

    if person_id in sent_ids:
        status = "重複"
        i += 1
        print(person_id, status, "剩餘預算：", remaining,
              "成功人數：", len(sent_ids))
        continue

    if unsubscribed == True:
        status = "已退訂"
        i += 1
        print(person_id, status, "剩餘預算：", remaining,
              "成功人數：", len(sent_ids))
        continue

    if cost > remaining:
        status = "預算不足"
        i += 1
        print(person_id, status, "剩餘預算：", remaining,
              "成功人數：", len(sent_ids))
        continue

    status = "已發送"
    remaining -= cost
    sent_ids.append(person_id)

    i += 1

    print(person_id, status, "扣款：", cost,
          "剩餘預算：", remaining,
          "成功人數：", len(sent_ids))

print("\n===== 最終結果 =====")
print("成功發送 ID：", sent_ids)
print("總花費：", BUDGET - remaining)
print("剩餘預算：", remaining)
print("實際檢查筆數：", checked)
print("未檢查筆數：", len(candidates) - i)

#測試二
MAX_SENDS = 4
print("學號", student_id, "測試二", "預算", BUDGET, "人數上限", MAX_SENDS)
# TODO：貼上測試一的完整解題流程，執行並保留輸出。
remaining = BUDGET
sent_ids = []
i = 0
checked = 0

while i < len(candidates):

    if len(sent_ids) >= MAX_SENDS:
        break

    person = candidates[i]
    person_id = person["id"]
    cost = person["cost"]
    unsubscribed = person["unsubscribed"]

    checked += 1

    if person_id in sent_ids:
        status = "重複"
        i += 1
        print(person_id, status, "剩餘預算：", remaining,
              "成功人數：", len(sent_ids))
        continue

    if unsubscribed == True:
        status = "已退訂"
        i += 1
        print(person_id, status, "剩餘預算：", remaining,
              "成功人數：", len(sent_ids))
        continue

    if cost > remaining:
        status = "預算不足"
        i += 1
        print(person_id, status, "剩餘預算：", remaining,
              "成功人數：", len(sent_ids))
        continue

    status = "已發送"
    remaining -= cost
    sent_ids.append(person_id)

    i += 1

    print(person_id, status, "扣款：", cost,
          "剩餘預算：", remaining,
          "成功人數：", len(sent_ids))

print("\n===== 最終結果 =====")
print("成功發送 ID：", sent_ids)
print("總花費：", BUDGET - remaining)
print("剩餘預算：", remaining)
print("實際檢查筆數：", checked)
print("未檢查筆數：", len(candidates) - i)
