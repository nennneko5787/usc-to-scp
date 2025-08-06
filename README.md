# usc-to-scp

譜面ファイル(Chart Cyanvas に対応していた譜面ファイル)を Sonolus の譜面ファイルに変換し、それを Sonolus の SCP ファイルにパックする Web サーバー群。

## How to setup

### 必要なもの

- Node.js
- Python 3.10 以降 (その前のバージョンから動くかもしれないけど非推奨です)

### １つめの Web サーバー「convert-server」のセットアップ

```
cd convert-server
npm install
npm run dev
```

3000 番ポートで動きます

### ２つめの Web サーバー「package-server」のセットアップ

###### (Mac/Linux)

```
cd package-server
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --host 0.0.0.0 --port 8001
```

###### (Windows)

```
cd package-server
py -m venv venv
./venv/Scripts/Activate
pip install -r requirements.txt
uvicorn main:app --host 0.0.0.0 --port 8001
```

こちらのポートはお好みで決めてください
