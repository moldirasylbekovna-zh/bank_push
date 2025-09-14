# test_run.py
import os
import pandas as pd
from process_client import process_one_client

DATA_DIR = "data"  # путь к папке с CSV файловыми клиента

# выбираем одного клиента, например client_1
client_id = 1
tx_file = os.path.join(DATA_DIR, f"client_{client_id}_transactions_3m.csv")
tr_file = os.path.join(DATA_DIR, f"client_{client_id}_transfers_3m.csv")

if not os.path.exists(tx_file) or not os.path.exists(tr_file):
    print(f"[!] Нет файлов для клиента {client_id}")
else:
    result = process_one_client(client_id, tx_file, tr_file)
    # показываем результат
    print("\n=== Результат для одного клиента ===")
    print(f"Client ID: {result['client_code']}")
    print(f"Рекомендованный продукт: {result['product']}")
    print(f"Топ-3 продукта: {result.get('top_products', [])}")
    print(f"Push-уведомление:\n{result['push_notification']}")
