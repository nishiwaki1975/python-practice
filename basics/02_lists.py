"""
リストの練習
"""

#1.リストの作成
fruits: list[str] = ["apple", "banana", "cherry"]
numbers: list[int] = [10, 20, 30, 40, 50]
print(f"fruits = {fruits}")
print(f"numbers = {numbers}")
#2.インデックスを使って要素にアクセス
print(f"最初の果実: {fruits[0]}")
print(f"最後の果実: {fruits[-1]}")

#3.リストのスライス
print(f"先頭２つ: {fruits[:2]}")
print(f"二番目以降: {fruits[1:]}")
print(f"全体コピー: {numbers[:]}")

#4.リストの変更
fruits.append("date")
print(f"append 後: {fruits}")

removed = fruits.pop()
print(f"pop で取り出し: {removed}, 残り: {fruits}")

fruits.remove("banana")
print(f"remove 後: {fruits}")

#5.リストの長さとその他の操作
print(f"numbers の長さ: {len(numbers)}")
print(f"30 は numbers に含まれる? {30 in numbers}")
print(f"99 は numbers に含まれる? {99 in numbers}")

#6.ソート
scores: list[int] = [85, 42, 73, 91, 56]
scores.sort()
print(f"昇順ソート: {scores}")
scores.sort(reverse=True)
print(f"降順ソート: {scores}")
