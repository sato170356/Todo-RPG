# server/app.py

from flask import Flask, jsonify, request
from flask_cors import CORS

# Flaskアプリケーションのインスタンス化
app = Flask(__name__) 
CORS(app)

# データの定義
data = {
    "todos": [
        {"id": 1, "task": "環境構築を完了する", "done": False},
        {"id": 2, "task": "Next.jsの画面構成を考える", "done": False},
    ],
    "character": {
        "name": "勇者コーディング",
        "level": 1,
        "exp": 0,
        "hp": 100,
        "attack": 10,
        "defense": 5
    }
}
next_todo_id = 3

# APIルートの開始 - 動作確認用
@app.route('/')
def home():
    """動作確認用のルート"""
    return "Todo-RPG Server is running!"

# 全データ取得API
@app.route('/api/data', methods=['GET'])
def get_all_data():
    """TODOリストとキャラクターデータを返す"""
    return jsonify(data)

# 新しいTODOを追加するAPI
@app.route('/api/todos', methods=['POST'])
def add_todo():
    global next_todo_id
    new_task = request.json.get('task')
    if not new_task:
        return jsonify({"error": "タスク名が必要です"}), 400

    new_todo = {
        "id": next_todo_id,
        "task": new_task,
        "done": False
    }
    data["todos"].append(new_todo)
    next_todo_id += 1
    return jsonify(data), 201

# TODOの完了状態を更新するAPI
@app.route('/api/todos/<int:todo_id>', methods=['PUT'])
def update_todo(todo_id):
    todo = next((t for t in data["todos"] if t["id"] == todo_id), None)
    
    if not todo:
        return jsonify({"error": "TODOが見つかりません"}), 404
    
    is_done = request.json.get('done', todo['done'])
    todo['done'] = is_done
    
    # 経験値・ステータス計算ロジック（現時点では仮実装）
    if is_done:
        if 'rewarded' not in todo or todo['rewarded'] == False: 
            data["character"]["exp"] += 10
            todo['rewarded'] = True
            print(f"✅ TODO ID:{todo_id} が完了し、経験値を10獲得しました！")

    return jsonify(data)