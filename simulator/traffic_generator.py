import requests
import threading
import time
import random

URL = "http://127.0.0.1:5000"


def send_request(client_id, label):
    """Send one request to the server."""

    start = time.time()

    try:
        response = requests.get(
            URL,
            params={
                "client_id": client_id,
                "label": label
            },
            timeout=5
        )

        response_time = round(time.time() - start, 4)

        requests.get(
            URL,
            params={
                "client_id": client_id,
                "response_time": response_time,
                "label": label
            },
            timeout=5
        )

    except Exception:
        pass


def traffic_worker(client_id, label, delay):
    """Continuously send traffic until the phase ends."""

    while RUNNING:

        send_request(client_id, label)

        time.sleep(random.uniform(*delay))


def run_phase(name, duration, clients, delay, label):

    global RUNNING

    print("\n" + "=" * 60)
    print(name)
    print("=" * 60)

    RUNNING = True

    threads = []

    prefix = "client" if label == "BENIGN" else "bot"

    for i in range(clients):

        t = threading.Thread(
            target=traffic_worker,
            args=(f"{prefix}_{i}", label, delay),
            daemon=True
        )

        threads.append(t)
        t.start()

    time.sleep(duration)

    RUNNING = False

    for t in threads:
        t.join(timeout=1)

    print(f"{name} Finished")


# ----------------------------------------------------
# Simulation Timeline
# ----------------------------------------------------

timeline = [

    # 10 seconds normal browsing
    {
        "name": "NORMAL TRAFFIC",
        "duration": 10,
        "clients": 10,
        "delay": (1, 3),
        "label": "BENIGN"
    },

    # 5 second attack burst
    {
        "name": "DDoS ATTACK",
        "duration": 5,
        "clients": 200,
        "delay": (0.001, 0.01),
        "label": "ATTACK"
    },

    # 15 seconds normal
    {
        "name": "NORMAL TRAFFIC",
        "duration": 15,
        "clients": 12,
        "delay": (1, 2),
        "label": "BENIGN"
    },

    # 7 second attack
    {
        "name": "DDoS ATTACK",
        "duration": 7,
        "clients": 250,
        "delay": (0.001, 0.008),
        "label": "ATTACK"
    },

    # 12 second normal
    {
        "name": "NORMAL TRAFFIC",
        "duration": 12,
        "clients": 8,
        "delay": (1, 3),
        "label": "BENIGN"
    },

    # Final attack
    {
        "name": "FINAL DDoS ATTACK",
        "duration": 10,
        "clients": 300,
        "delay": (0.001, 0.005),
        "label": "ATTACK"
    }

]


for phase in timeline:
    run_phase(
        phase["name"],
        phase["duration"],
        phase["clients"],
        phase["delay"],
        phase["label"]
    )

print("\nSimulation Completed.")