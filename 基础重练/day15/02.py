import logging

logging.basicConfig(
    filename="run.log",
    level=logging.INFO,
    encoding="utf-8"
)

logging.info("开始了")
logging.warning("跳过第2行")

# 以后凡是往文件里写中文（open()、logging），一律带上 encoding="utf-8"。没有例外。