"""04.py —— 数一数：不给例子 / 给两个例子，各成功几次"""
import json, os, requests
os.environ["NO_PROXY"] = "127.0.0.1,localhost"
from client import URL_EXTRACT, SHOTS      # 例子放在 client.py，两个脚本共用


def raw_reply(text, shots):
    """照 extract() 拼 messages，但**不洗**——原文原样返回"""
    msgs = []
    for q, a in shots:
        msgs += [{"role": "user", "content": q}, {"role": "assistant", "content": a}]
    msgs.append({"role": "user", "content": text})
    resp = requests.post(URL_EXTRACT, json={"messages": msgs}, timeout=10)
    return resp.json()["choices"][0]["message"]["content"]


def count_ok(shots, n=6):
    ok = 0
    for _ in range(n):
        try:
            json.loads(raw_reply("明天交周报", shots))
            ok += 1
        except json.JSONDecodeError:
            pass
    return ok


print("不给例子  ：", count_ok([]), "/ 6")
print("给两个例子：", count_ok(SHOTS), "/ 6")
