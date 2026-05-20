# python-practice

Python の基礎を写経しながら身につけるための練習リポジトリ。
6ヶ月の AI 開発ロードマップ(月1 週2)の学習記録。

## 環境

- Python 3.12(`uv` で管理)
- パッケージマネージャ: [uv](https://docs.astral.sh/uv/)

## 構成

.
├── basics/              # Python 基礎の写経
│   ├── 01_variables.py  # 変数・型・型変換・文字列メソッド
│   ├── 02_lists.py      # リスト操作
│   ├── 03_dicts.py      # 辞書操作
│   └── 04_control.py    # 制御構文(if/for/while)
├── main.py              # GitHub API を叩くサンプル
├── pyproject.toml       # プロジェクト設定
└── uv.lock              # 依存関係のロックファイル


## 実行方法

```powershell
# 依存関係の同期
uv sync

# 個別ファイルの実行
uv run basics/01_variables.py
uv run main.py
```

## ライセンス

MIT
