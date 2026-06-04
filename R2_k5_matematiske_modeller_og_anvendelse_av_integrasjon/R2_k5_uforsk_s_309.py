import matplotlib.pyplot as plt

xstart = 0
xslutt = 5
ystart = 10
delta_x = .1
k = 1.08
xverdier = []
yverdier = []

x = xstart
y = ystart

while x <= xslutt:
    xverdier.append(x)
    yverdier.append(y)
    x = x + delta_x
    y = y + delta_x * k * y

plt.plot(xverdier, yverdier)
plt.show()
