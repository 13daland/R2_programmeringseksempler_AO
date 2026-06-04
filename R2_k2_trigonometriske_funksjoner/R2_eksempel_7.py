import matplotlib.pyplot as plt
import pandas as pd
import scipy.optimize as opt
import numpy as np


# Importerer datasettet med Pandas (OBS! Legg "pandas.csv" i samme mappe som denne filen!)
df = pd.read_csv("tidevann-oslo.csv", decimal=".", comment="#", sep=";")

# Gjør om kolonner til lister

timer = df["Timer"].tolist()
vannstand = df["Vannstand"].tolist()

# Definerer formen til funksjonen som skal brukes.
def f(x, A, c, fi, d):
    return A*np.sin(c*x + fi) + d

# Gjennomfører regresjonen.
# curve_fit returnerer to lister, så vi må lagre resultatet med to variabler.
# popt (parametre optimalisert) og pcov (paremeter kovarians, altså gjensidig avhengighet)
# Vi trenger ikke pcov til noe spesielt i VGS-matte, men bruker popt som vil gi
# beste tilpasning til variablene i den rekkefølgen de står i funksjonen (ikke x).

# p0 er startverdi for parametrene. Disse kan hoppes over, men er nyttige for å finne beste
# tilpassede parameterverdier ved å tvinge regresjonen til å starte nær der du tror de skal være.
popt, pcov = opt.curve_fit(f, timer, vannstand, p0=[21, .5, -7, 60])

print(popt)

# Henter ut koeffisientene fra lista popt
A, c, fi, d = popt

# Regner ut verdier fra modellen
xverdier = np.arange(timer[0], timer[-1], .1)
yverdier = f(xverdier, A, c, fi, d)

# Tegner datasett og modell
plt.plot(timer, vannstand, "x", label="Målinger")
plt.plot(xverdier, yverdier, label="Modell")
plt.legend(loc="lower left")
plt.xlabel("Tid [timer]")
plt.ylabel("Vannhøyde [cm]")
plt.tight_layout()
plt.show()