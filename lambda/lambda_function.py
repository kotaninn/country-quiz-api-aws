import json
import random

QUIZZES = [
    {"country": "フランス", "question": "首都はどこ？", "answer": "パリ"},
    {"country": "オーストラリア", "question": "首都はどこ？", "answer": "キャンベラ"},
    {"country": "カナダ", "question": "首都はどこ？", "answer": "オタワ"},
    {"country": "ブラジル", "question": "首都はどこ？", "answer": "ブラジリア"},
    {"country": "トルコ", "question": "首都はどこ？", "answer": "アンカラ"},
]

def lambda_handler(event, context):
    return {
        "statusCode": 200,
        "headers": {"Content-Type": "application/json; charset=utf-8"},
        "body": json.dumps(random.choice(QUIZZES), ensure_ascii=False),
    }
