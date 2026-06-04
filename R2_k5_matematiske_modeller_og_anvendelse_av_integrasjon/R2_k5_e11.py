import scipy.optimize as opt
import matplotlib.pyplot as plt
import numpy as np


# UTFORMING AV FUNKSJON, endre denne til
# type funksjon du skal gjøre regresjon på.
def f(x, A, c, phi, d):
    return A*np.sin(c*x+phi)+d

# x-verdier
x_data = [0, 2, 3, 6, 7, 9, 12, 13, 15, 16, 19, 21, 22, 24]
# y-verdier
y_data = [114, 94, 96, 140, 156, 167, 123, 103, 83, 88, 141, 164, 161, 131]

# Gjennomfører regresjonen, la denne stå.
[popt, pcov] = opt.curve_fit(f, x_data, y_data)

# Printer koeffisientene.
print(popt)

# Endre denne til å sette inn alle variabler fra den originale funksjonen.
# OBS rekkefølgen er viktig her!
[A, c, phi, d] = popt

# Endre x_start og x_stopp til ønskede verdier. min(x_data) tar minste verdi av x.
# høyere n_steg gir bedre oppløsning på grafen.
x_start = min(x_data)
x_stopp = max(x_data)
n_steg = 100

xvals = np.linspace(x_start, x_stopp, n_steg)

# Endre variablene etter xvals i f(xvals, ...)
yvals = f(xvals, A, c, phi, d)
plt.plot(xvals, yvals, label="Modell")
plt.plot(x_data, y_data, "+", label="Rådata")
plt.legend()
plt.xlabel(R"Tid [$h$]")
plt.ylabel(R"Dybde [$cm$]")
plt.tight_layout()
plt.show()

