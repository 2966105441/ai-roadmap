import logging
logging.basicConfig(
    filename="run2.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    encoding="utf-8",
)

logging.info("开始了")
logging.warning("跳过第2行：坏行没有逗号")
logging.error("第4行读不了：午饭,abc")

logging.basicConfig(
    filename="run3.log",
    level=logging.INFO,

)