import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("vanntemperatur.csv", sep=";", decimal=".", comment="#")

tid = df["Tid"].tolist()
temperatur = df["Temperatur"].tolist()

xstart = tid[0]
ystart = temperatur[0]
xslutt = tid[-1]
dx = 1

k = -0.0187
T = 27

xverdier = []
yverdier = []

x = xstart
y = ystart

while x <= xslutt:
    xverdier.append(x)
    yverdier.append(y)

    x = x + dx
    y = y + dx * k * (y - T)

plt.plot(tid, temperatur, "x", label="Målinger")
plt.plot(xverdier, yverdier, label="Modell")
plt.legend()
plt.xlabel(R"Tid [$s$]")
plt.ylabel(R"Temperatur [$\degree C$]")
plt.tight_layout()
plt.show()