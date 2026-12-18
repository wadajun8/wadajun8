# docs

このリポジトリは GitHub プロフィールページに表示される README 用です。
プロフィールの見た目を保つため、構造と必要なものの説明はこのファイルに置いています。

## 構造

- `README.md` … プロフィールページに表示される本体（バナー＋大学名の1行）
- `assets/banner-light.svg` / `assets/banner-dark.svg` … GitHub のライト／ダーク表示用バナー
- `assets/generate_banner.py` … バナーを生成するスクリプト
- `docs/making-of.md` … 制作記録

## 必要なもの

- バナーを作り直すとき: Python 3（標準ライブラリのみ）
  `python3 assets/generate_banner.py` を実行すると `assets/` の SVG 2枚が上書きされる
