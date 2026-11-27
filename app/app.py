import random
from flask import Flask, jsonify

app = Flask(__name__)
app.json.ensure_ascii = False

QUIZZES = [
    {"country": "フランス", "question": "首都はどこ？", "answer": "パリ"},
    {"country": "オーストラリア", "question": "首都はどこ？", "answer": "キャンベラ"},
    {"country": "カナダ", "question": "首都はどこ？", "answer": "オタワ"},
    {"country": "ブラジル", "question": "首都はどこ？", "answer": "ブラジリア"},
    {"country": "トルコ", "question": "首都はどこ？", "answer": "アンカラ"},
]

@app.get("/")
def health():
    return jsonify(status="ok")

@app.get("/quiz")
def quiz():
    return jsonify(random.choice(QUIZZES))
