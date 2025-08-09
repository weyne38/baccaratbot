# simulator.py
import random, csv, datetime, os
os.makedirs("data", exist_ok=True)

def generate_file(out, n=300, seed=42, probs=None):
    random.seed(seed)
    choices = ["P","B","T"]
    if probs is None:
        probs = [0.446, 0.458, 0.096]
    with open(out, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["timestamp","result"])
        for i in range(n):
            ts = (datetime.datetime.now() - datetime.timedelta(seconds=(n-i)*3)).isoformat()
            r = random.choices(choices, probs)[0]
            w.writerow([ts, r])
    print("Gerado:", out)

if __name__ == "__main__":
    os.makedirs("data", exist_ok=True)
    generate_file("data/history_baccarat.csv", n=600, seed=1)
    generate_file("data/history_bacbo.csv", n=600, seed=2)
