# 武蔵野大学サイトマップ抽出（最終課題）

### 学生情報
- 名前：李品翼  
- 学科：データサイエンス学科  

### 課題内容
武蔵野大学の公式サイト（https://www.musashino-u.ac.jp/）から、  
同じドメイン内のページをたどって、URLと<title>を辞書型で集めるプログラムを作成しました。  

### プログラムの説明
- requests と BeautifulSoup を使ってHTMLを取得しました。  
- <a>タグのリンクを順番にたどり、musashino-u.ac.jp ドメイン内のみ探索しています。  
- URLを key、<title> の文字列を value として辞書に保存しました。  
- print() で出力し、同時に sitemap.json にも保存されます。  

### 実行方法
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python main.py
