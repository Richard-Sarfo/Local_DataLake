"""Generate a deterministic raw_sales.csv for the lakehouse lab.

Runs inside the lab's Python/dbt container. Writes to /data/raw/raw_sales.csv
(which is mounted from ./data/raw on the host).
"""

from __future__ import annotations

import csv
import random
from datetime import date, timedelta
from pathlib import Path

OUT = Path("/data/raw/raw_sales.csv")

CUSTOMERS = [
    (1001, "Ama Mensah",      "ama@example.com",      "Accra",       "GH"),
    (1002, "Kwame Boateng",   "kwame@example.com",    "Kumasi",      "GH"),
    (1003, "Akosua Owusu",    "akosua@example.com",   "Takoradi",    "GH"),
    (1004, "Yaw Darko",       "yaw@example.com",      "Tamale",      "GH"),
    (1005, "Efua Asante",     "efua@example.com",     "Cape Coast",  "GH"),
    (1006, "Kojo Nkrumah",    "kojo@example.com",     "Accra",       "GH"),
    (1007, "Adjoa Frimpong",  "adjoa@example.com",    "Lagos",       "NG"),
    (1008, "Chinedu Okafor",  "chinedu@example.com",  "Lagos",       "NG"),
    (1009, "Ngozi Eze",       "ngozi@example.com",    "Abuja",       "NG"),
    (1010, "Jomo Kimathi",    "jomo@example.com",     "Nairobi",     "KE"),
]

PRODUCTS = [
    (501, "Wireless Mouse",      "Accessories",  25.00),
    (502, "Mechanical Keyboard", "Accessories", 120.00),
    (503, "USB-C Hub",           "Accessories",  45.00),
    (504, '27" Monitor',         "Displays",    310.00),
    (505, "Laptop Stand",        "Accessories",  60.00),
    (506, "Noise-Cancel Headset","Audio",       180.00),
    (507, "Webcam 1080p",        "Video",        75.00),
    (508, "External SSD 1TB",    "Storage",     110.00),
]

START = date(2025, 1, 1)
END   = date(2025, 6, 30)


def main() -> None:
    random.seed(42)
    OUT.parent.mkdir(parents=True, exist_ok=True)

    days = (END - START).days
    rows: list[dict] = []
    order_id = 9000

    for _ in range(500):
        order_id += 1
        cust = random.choice(CUSTOMERS)
        prod = random.choice(PRODUCTS)
        qty  = random.randint(1, 4)
        sale_date = START + timedelta(days=random.randint(0, days))
        discount = round(random.uniform(0.05, 0.15), 2) if random.random() < 0.03 else 0.0
        unit_price = prod[3]
        amount = round(qty * unit_price * (1 - discount), 2)
        rows.append({
            "order_id":         order_id,
            "sale_date":        sale_date.isoformat(),
            "customer_id":      cust[0],
            "customer_name":    cust[1],
            "customer_email":   cust[2],
            "customer_city":    cust[3],
            "customer_country": cust[4],
            "product_id":       prod[0],
            "product_name":     prod[1],
            "product_category": prod[2],
            "quantity":         qty,
            "unit_price":       unit_price,
            "discount":         discount,
            "amount":           amount,
        })

    rows.sort(key=lambda r: (r["sale_date"], r["order_id"]))

    with OUT.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    print(f"Wrote {len(rows)} rows to {OUT}")


if __name__ == "__main__":
    main()
