# 🏓 卓球用品 特化型価格比較サイト (Ver 2.0)

このプロジェクトは、卓球用品の価格比較サイトのプロトタイプです。
Amazon、楽天、ジャスポなどのショップから価格情報を収集し、商品名寄せ（名寄せ）を行って最安値を表示します。

## セットアップ手順

Python環境が整っていることを前提とします。

1. **ディレクトリへの移動**
   ```bash
   cd c:\Users\bi23043\.gemini\テスト\tt-price-compare
   ```

2. **依存ライブラリのインストール**
   ```bash
   pip install django janome
   ```

   **簡単セットアップ**
   `setup.bat` を実行すると、**仮想環境(venv)の作成**、ライブラリのインストール、データベース初期化までを一括で行います。
   ```cmd
   setup.bat
   ```
   
   **手動で実行する場合**
   
   1. 仮想環境の作成と有効化
      ```bash
      # Windows
      python -m venv venv
      venv\Scripts\activate
      ```
   
   2. ライブラリのインストール
      ```bash
      pip install django janome requests beautifulsoup4
      ```

   3. データベースの初期化
   ```bash
   python manage.py makemigrations core
   python manage.py migrate
   ```

4. **マスターデータの登録 (Seed Data)**
   主要なラバー（テナジー、ディグニクスなど）をデータベースに登録します。
   ```bash
   python manage.py seed_data
   ```

5. **クローラー＆名寄せの実行**
   モック（模擬）データを使用して、スクレイピングと名寄せの動作を確認します。
   ```bash
   python manage.py run_crawl
   ```
   成功すると、"Matched: ..." というログが表示され、商品の紐付けが行われます。

6. **サーバーの起動**
   ```bash
   python manage.py runserver
   ```
   ブラウザで `http://127.0.0.1:8000/` にアクセスしてください。

## 機能の確認方法

- **検索**: 検索バーに「テナジー」や「05」と入力して検索してください。
- **結果表示**: 名寄せされた商品（例：Tenergy 05）の下に、各ショップの価格リストが表示されます。最安値が強調表示されます。

## ファイル構成

- `core/`: データベースモデル、スクレイピング、名寄せロジック
- `web/`: 画面表示（View, Template）
- `manage.py`: Django管理コマンド
