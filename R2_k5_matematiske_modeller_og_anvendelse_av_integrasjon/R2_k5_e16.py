import matplotlib.pyplot as plt
import pandas as pd

m = .89
D = 25.7
q = 2.3
tstart = 0
ystart = 0.17
vstart = 0
tslutt = 14
dt = 0.01

tverdier = []
yverdier = []
vverdier = []

t = tstart
y = ystart
v = vstart

while t <= tslutt:
    tverdier.append(t)
    yverdier.append(y)
    vverdier.append(v)

    t = t + dt
    y = y + dt * v
    v = v + dt * (-q/m * v-D/m*y)

plt.plot(tverdier, yverdier, "k")

#Legger til følgende kode for å sammenlikne modellen med datasettet:

df = pd.read_csv("pendel-med-demping.csv", sep=";", decimal=".", comment="#")

tid = df["t"].tolist()
utslag = df["y"].tolist()

plt.plot(tid, utslag, "r.")
plt.show()




