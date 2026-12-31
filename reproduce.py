"""Recreate the OCR review experiment, static fixture and sensitivity checks."""
import json
from pathlib import Path
import numpy as np
from sklearn.datasets import load_digits
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

def experiment(seed):
    digits = load_digits()
    train, test = train_test_split(np.arange(len(digits.target)), test_size=0.30,
                                   stratify=digits.target, random_state=seed)
    model = LogisticRegression(max_iter=2000, C=1.0)
    model.fit(digits.data[train] / 16, digits.target[train])
    probabilities = model.predict_proba(digits.data[test] / 16)
    rows = []
    for index, scores in zip(test, probabilities):
        order = np.argsort(-scores, kind="stable")
        first, second = order[:2]
        rows.append(dict(id=int(index), actual=int(digits.target[index]),
                         predicted=int(first), runner=int(second), confidence=float(scores[first]),
                         gap=float(scores[first]-scores[second])))
    return rows

def summary(rows):
    errors = sum(r['actual'] != r['predicted'] for r in rows)
    results = []
    for budget in (10, 25, 50):
        for key in ('gap','confidence'):
            queue = sorted(rows, key=lambda r: (r[key],r['id']))[:budget]
            hits = sum(r['actual'] != r['predicted'] for r in queue)
            results.append((budget,key,hits))
    return len(rows),errors,results

if __name__ == '__main__':
    for seed in (42,7,19,73,101):
        rows = experiment(seed)
        print(seed, summary(rows))
        if seed == 42:
            output = 'const samples = ' + json.dumps(rows,separators=(',',':')) + ';\n'
            Path(__file__).with_name('sample.js').write_text(output, encoding='utf-8')

