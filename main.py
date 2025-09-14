import os
import pandas as pd
from process_client import process_one_client

DATA_DIR = "data"

def run_all_clients():
    results = []
    
    for i in range(1, 61):  # клиенты 1–60
        tx_file = os.path.join(DATA_DIR, f"client_{i}_transactions_3m.csv")
        tr_file = os.path.join(DATA_DIR, f"client_{i}_transfers_3m.csv")

        if not os.path.exists(tx_file) or not os.path.exists(tr_file):
            print(f"[!] Нет файлов для клиента {i}, пропускаем")
            continue

        try:
            result = process_one_client(i, tx_file, tr_file)
            results.append(result)
        except Exception as e:
            print(f"[Ошибка] клиент {i}: {e}")

    # сохраняем общий результат
    df = pd.DataFrame(results)
    df.to_csv("all_clients_output.csv", index=False, encoding="utf-8-sig")
    print("\n✅ Готово! Результаты сохранены в all_clients_output.csv")

if __name__ == "__main__":
    run_all_clients()
