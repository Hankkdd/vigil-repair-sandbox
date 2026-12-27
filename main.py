import json
import time

from orders import parse_amount


def log(level, text):
    print(level, text, flush=True)


log("INFO", "worker started")
with open("/data/orders.json", encoding="utf-8") as f:
    orders = json.load(f)
for order in orders:
    time.sleep(1)
    log("INFO", f"processing {order}")
    log("INFO", f"total={parse_amount(order['amount'])}")
log("INFO", "all orders done")
while True:
    time.sleep(60)
