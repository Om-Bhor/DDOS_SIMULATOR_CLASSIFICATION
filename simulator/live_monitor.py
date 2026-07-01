import subprocess
import time
import os

print("=" * 50)
print(" Real-Time DDoS Monitor Started")
print("=" * 50)

last_size = 0

while True:

    size = os.path.getsize("data/traffic.csv")

    if size != last_size:

        last_size = size

        print("New traffic detected")

        subprocess.run(
            ["python","simulator/feature_extraction.py"]
        )

        subprocess.run(
            ["python","simulator/predict.py"]
        )

    time.sleep(2)