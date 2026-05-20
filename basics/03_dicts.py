"""
辞書の練習
"""

# 辞書の作成
person: dict[str, str] = {
    "name": "Yuuki",
    "city": "tachikawa",
    "job": "事務職",
}
scores: dict[str, int] = {
    "math": 85,
    "english": 72,
    "science": 90,
}
print(f"person: {person}")
print(f"scores: {scores}")

# 辞書の値の取得
print(f"名前: {person['name']}")
print(f"数学のスコア: {scores['math']}")

# getで安全に取り出す
print(f"hobby (存在しない): {person.get('hobby')}")
print(f"hobby (デフォルト指定): {person.get('hobby', '未設定')}")

# 辞書の値の更新
person["age"] = "30"
person["city"] = "立川"
print(f"追加・更新後: {person}")

#削除
del person["job"]
print(f"job 削除後: {person}")

#　存在チェック（inはキーを見る)
print(f"'name' は peson にある？ {'name' in person}")
print(f"'Yuuki' は person にある？ {'Yuuki' in person}")

#　キー等の一覧
print(f"全キー: {list(scores.keys())}")
print(f"全値: {list(scores.values())}")
print(f"全アイテム: {list(scores.items())}")
