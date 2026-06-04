import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import scipy.optimize as opt

def f(x, A, k, c, fi):
    return A * np.exp(k*x)*np.sin(c*x+fi)

df = pd.read_csv("pendel-med-demping.csv", comment="#", sep=";", decimal=".")
tid = df["t"].tolist()
utslag = df["y"].tolist()

popt, pcov = opt.curve_fit(f, tid, utslag, p0=[.15, -.7, 6, 1.6])

print(popt)
A, k, c, fi = popt

xverdier = np.linspace(tid[0], tid[-1], 1000)
yverdier = f(xverdier, A, k, c, fi)

plt.plot(xverdier, yverdier, "k", label="Modell")
plt.plot(tid, utslag, "r.", label="Målinger")
plt.legend()
plt.xlabel(R"Tid [$s$]")
plt.ylabel(R"Utslag [$cm$]")
plt.hlines(y=0, xmin=0, xmax=tid[-1], color="b", linestyles="dashed")
plt.tight_layout()
plt.show()
