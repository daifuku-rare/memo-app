import json
from flask import Flask, jsonify, request, Response, send_from_directory
from database import init_db, get_all_memos, get_memo, create_memo, update_memo, delete_memo

app = Flask(__name__)
app.config["JSON_AS_ASCII"] = False

init_db()

def create_json_response(data, status_code=200):
    json_string = json.dumps(data, ensure_ascii=False, indent=2)
    return Response(json_string, mimetype='application/json; charset=utf-8'), status_code

@app.route("/")
def index():
    return send_from_directory("static", "index.html")

# メモ一覧の取得
@app.route("/api/memos", methods=["GET"])

def api_get_memos():
    memos = get_all_memos()
    return create_json_response(memos)

@app.route("/api/memos", methods=["POST"])
def api_create_memo():
    data = request.get_json()

    if not data:
        return create_json_response({"error": "リクエストが空です"}, 400)
    
    title = data.get("title")
    body = data.get("body")

    if not title or not body:
        return create_json_response({"error": "title と body は必須です"}, 400)
    
    memo_id = create_memo(title, body)

    memo = get_memo(memo_id)
    return create_json_response(memo, 201)

@app.route("/api/memos/<int:id>", methods=["GET"])
def api_get_memo(id):
    memo = get_memo(id)

    if not memo:
        return create_json_response({"error": "メモは見つかりません"}, 404)
    
    return create_json_response(memo)

@app.route("/api/memos/<int:id>", methods=["PUT"])
def api_update_memo(id):
    memo = get_memo(id)
    if not memo:
        return create_json_response({"error": "メモが見つかりません"}, 404)
    
    data = request.get_json()

    if not data:
        return create_json_response({"error": "リクエストボディが空です"}, 400)
    
    title = data.get("title")
    body = data.get("body")

    if not title or not body:
        return create_json_response({"error": "title と body は必須です"}, 400)
    
    update_memo(id, title, body)

    updated_memo = get_memo(id)
    return create_json_response(updated_memo)

@app.route("/api/memos/<int:id>", methods=["DELETE"])
def api_delete_memo(id):
    memo = get_memo(id)
    if not memo:
        return create_json_response({"error": "メモが見つかりません"}, 404)
    delete_memo(id)
    return create_json_response({"message": f"メモ (ID:{id}) を削除しました"})


if __name__ == "__main__":
    app.run(debug=True)
