"""纯离线参考实验。在独立作答或明确要求演示之后使用。Python 3.10+。"""
from pathlib import Path
from collections import Counter
import csv
from math import cos, isclose
from statistics import linear_regression
import sys

def fir(samples, rate, size):
    if size < 1 or rate <= 0:
        raise ValueError("窗口与采样率必须为正")
    for j in range(size-1, len(samples)):
        yield j/rate, (j-(size-1)/2)/rate, sum(samples[j-size+1:j+1])/size

def estimate(train, test):
    (a,w,t),(b,v,s) = train
    det = a*v-b*w
    if isclose(det, 0, abs_tol=1e-12):
        raise ValueError("本例两行相关，无法由这两条数据唯一辨识")
    inertia, damping = (t*v-s*w)/det, (a*s-b*t)/det
    prediction = inertia*test[0]+damping*test[1]
    return inertia, damping, prediction, test[2]-prediction

def pendulum(n, end, method):
    if n < 1 or end <= 0 or method not in ("Euler","RK4"):
        raise ValueError("核对步数、终点与算法")
    h = end/n
    x,v = .1,0.
    def f(x,v): return v,-x
    for i in range(n):
        u1,v1 = f(x,v)
        if method == "Euler":
            x,v = x+h*u1,v+h*v1
        else:
            u2,v2 = f(x+h*u1/2,v+h*v1/2)
            u3,v3 = f(x+h*u2/2,v+h*v2/2)
            u4,v4 = f(x+h*u3,v+h*v3)
            x,v = x+h*(u1+2*u2+2*u3+u4)/6,v+h*(v1+2*v2+2*v3+v4)/6
    return x,v,abs(x-.1*cos(end)),(x*x+v*v)/.01-1

def compare(csvfile):
    with Path(csvfile).open(encoding="utf-8-sig",newline="") as f:
        rows = list(csv.DictReader(f))
    counts = Counter((r["species"],r["sex"]) for r in rows)
    names = sorted(set(r["species"] for r in rows))
    print("species,female,male,NA")
    for name in names:
        print(name,*(counts[name,key] for key in ("female","male","NA")),sep=",")
    valid = [(r["species"],float(r["bill_length_mm"]),float(r["bill_depth_mm"])) for r in rows
             if r["bill_length_mm"] not in ("NA","") and r["bill_depth_mm"] not in ("NA","")]
    print("species,n,slope,intercept")
    for name in ["all"]+names:
        pairs=[(x,y) for k,x,y in valid if k==name or name=="all"]
        slope,intercept=linear_regression(*zip(*pairs))
        print(name,len(pairs),round(slope,5),round(intercept,5),sep=",")
    return counts,len(valid)

def main():
    args=sys.argv[1:]
    if args==["U32"]:
        print("available_s,center_s,mean")
        for row in fir([0,2,4,6,8,10],50,5): print(*row,sep=",")
    elif args==["U53"]:
        print("J,b,prediction,residual")
        print(*(round(v,6) for v in estimate([(2,0,.8),(0,3,.6)],(1,2,.9))),sep=",")
    elif args==["U52"]:
        print("method,end,n,h,angle,velocity,abs_error,relative_energy_drift")
        for t,ns in [(.2,[1,2]),(4.,[20,40,80,160])]:
            for mode in ["Euler","RK4"]:
                for n in ns:
                    print(mode,t,n,t/n,*pendulum(n,t,mode),sep=",")
    elif len(args)==2 and args[0]=="U62":
        compare(args[1])
    else:
        raise SystemExit("用法  python experiment.py U32 / U52 / U53  或  python experiment.py U62 penguins.csv")
if __name__=="__main__":
    main()
