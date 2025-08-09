# analyzer.py
import numpy as np
import pandas as pd
from collections import defaultdict, Counter
from sklearn.linear_model import LogisticRegression

VALID = {"P","B","T"}

def load_history(csv_path):
    try:
        df = pd.read_csv(csv_path, parse_dates=[0])
        # assume first column is timestamp, second is result
        if df.shape[1] < 2:
            return []
        results = df.iloc[:,1].astype(str).str.strip().str.upper()
        results = results[results.isin(list(VALID))]
        return list(results.values)
    except Exception:
        return []

def heuristic_signal(history, n=3):
    if len(history) < n:
        return {"signal": None, "score": 0.0, "reason": "not_enough_history"}
    last = history[-n:]
    cnt = Counter(last)
    if len(set(last)) == 1:
        opposite = {"P":"B", "B":"P", "T":"P"}[last[0]]
        return {"signal": opposite, "score": 0.6, "reason": f"streak_{last[0]}_contrarian"}
    if cnt['P'] > cnt['B']:
        return {"signal":"B", "score": 0.52, "reason":"majority_player_last_n"}
    elif cnt['B'] > cnt['P']:
        return {"signal":"P", "score":0.52, "reason":"majority_banker_last_n"}
    else:
        return {"signal": None, "score":0.0, "reason":"tie"}

class MarkovPredictor:
    def __init__(self):
        self.trans = defaultdict(Counter)

    def train(self, history):
        for a,b in zip(history, history[1:]):
            self.trans[a][b] += 1

    def predict(self, last):
        if not last or last not in self.trans:
            return None, 0.0
        nxt = self.trans[last].most_common(1)[0]
        return nxt[0], nxt[1] / sum(self.trans[last].values())

class SimpleMLPredictor:
    def __init__(self, k=3):
        self.k = k
        self.model = LogisticRegression(multi_class='multinomial', max_iter=500)
        self.is_trained = False

    def _encode(self, seq):
        arr = []
        for s in seq:
            v = [0,0,0]
            if s=='P': v[0]=1
            elif s=='B': v[1]=1
            elif s=='T': v[2]=1
            arr.extend(v)
        return arr

    def train(self, history):
        X = []
        y = []
        mapping = {'P':0,'B':1,'T':2}
        for i in range(self.k, len(history)):
            seq = history[i-self.k:i]
            X.append(self._encode(seq))
            y.append(mapping[history[i]])
        if len(X) == 0:
            self.is_trained = False
            return False
        try:
            self.model.fit(X, y)
            self.is_trained = True
            return True
        except Exception:
            self.is_trained = False
            return False

    def predict(self, last_k):
        if not self.is_trained or len(last_k) < self.k:
            return None, 0.0
        x = [self._encode(last_k[-self.k:])]
        try:
            probs = self.model.predict_proba(x)[0]
            idx = int(np.argmax(probs))
            label = {0:'P',1:'B',2:'T'}[idx]
            return label, float(probs[idx])
        except Exception:
            return None, 0.0
