"""制御構文の練習: if / for / while"""

# ==== if 文 ====
print("===== if 文 =====")

# 基本: if / elif / else
score = 75

if score >= 90:
    grade = "A"
elif score >=70:
    grade = "B"
elif score >= 50:
    grade = "C"
else:
    grade = "F"

print(f"スコア {score} →　評価 {grade}")

# 比較演算子と論理演算子
age = 25
has_license = True
if age >=18 and has_license:
    print("運転できる")
else:
    print("運転できない")


# in 演算子(リスト・文字列・辞書のキーに使える)
fruits = ["apple", "banana", "cherry"]
if "banana" in fruits:
    print("banana はリストにある")

# 三項演算子(条件式)
n = 7
parity = "偶数" if n % 2 == 0 else "奇数"
print(f"{n} は {parity}")

# ===== for 文 =====
print("\n===== for 文 =====")

# range で繰り返し
for i in range(5):
    print(f"i = {i}")

# range(start, stop, step)
for i in range(2, 11, 2):
    print(f"偶数: {i}")

# リストを回す
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(f"fruit: {fruit}")

# enumerate でインデックス付き
for index, fruit in enumerate(fruits):
    print(f"{index}: {fruit}")

# 辞書を回す(キー / 値 / 両方)
prices = {"apple": 100, "banana": 80, "cherry": 300}

for key in prices:
    print(f"key: {key}")

for value in prices.values():
    print(f"value: {value}")

for key, value in prices.items():
    print(f"{key} → {value}円")

# zip で複数のリストを同時に回す
names = ["Alice", "Bob", "Charlie"]
scores = [90, 75, 85]
for name, score in zip(names, scores):
    print(f"{name}: {score}点")

# ===== while 文 =====
print("\n===== while 文 =====")

# 基本: 条件が True の間ループ
count = 0
while count < 3:
    print(f"count = {count}")
    count += 1  # 忘れると無限ループになる

# break: ループを抜ける
n = 0
while True:  # 一見無限ループだが、break で抜ける
    if n >= 5:
        break
    print(f"n = {n}")
    n += 1

# continue: 次の周回にスキップ
for i in range(10):
    if i % 2 == 0:
        continue  # 偶数はスキップ
    print(f"奇数のみ: {i}")