import requests
import threading
import time
import random

URL = "http://127.0.0.1:5000"

def client(client_id):

    for _ in range(20):

        start = time.time()

        r = requests.get(
            URL,
            params={
                "client_id": client_id,
                "label": "BENIGN"
            }
        )

        response_time = round(time.time() - start, 4)

        requests.get(
            URL,
            params={
                "client_id": client_id,
                "response_time": response_time,
                "label": "BENIGN"
            }
        )

        time.sleep(random.uniform(1, 3))

threads = []

for i in range(5):
    t = threading.Thread(
        target=client,
        args=(f"client_{i}",)
    )
    threads.append(t)
    t.start()

for t in threads:
    t.join()

print("Done")