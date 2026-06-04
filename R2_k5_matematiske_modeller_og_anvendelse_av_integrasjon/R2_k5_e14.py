tstart = 0
vstart = 55
tslutt = 5
dt = 0.01

m = 90
g = 9.81
k = 100

t = tstart
v = vstart

while t <= tslutt:
    t = t + dt
    v = v + dt * (g - k/m*v)

print(v)