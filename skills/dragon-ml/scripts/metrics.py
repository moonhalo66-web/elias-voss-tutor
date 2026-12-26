"""Compute one-vs-rest counts from aligned integer labels. Never infer a missing denominator."""
import argparse
import json


def evaluate(truth, pred, target):
    if not truth or len(truth) != len(pred):
        raise ValueError("Both label sequences must be nonempty and equally long")
    tp = fp = fn = tn = correct = 0
    for y, p in zip(truth, pred):
        correct += y == p
        if y == target:
            if p == target:
                tp += 1
            else:
                fn += 1
        elif p == target:
            fp += 1
        else:
            tn += 1
    def ratio(num, denom):
        return num / denom if denom else None
    return dict(target=target, tp=tp, fp=fp, fn=fn, tn=tn,
                precision=ratio(tp, tp+fp), recall=ratio(tp, tp+fn),
                f1=ratio(2*tp, 2*tp+fp+fn), accuracy_all_labels=correct/len(truth))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--truth", nargs="+", type=int, required=True)
    ap.add_argument("--pred", nargs="+", type=int, required=True)
    ap.add_argument("--target", type=int, required=True)
    a = ap.parse_args()
    try:
        print(json.dumps(evaluate(a.truth, a.pred, a.target)))
    except ValueError as error:
        ap.error(str(error))
