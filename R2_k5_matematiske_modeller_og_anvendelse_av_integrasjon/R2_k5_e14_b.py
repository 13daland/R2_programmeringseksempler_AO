def f(m):
    tstart = 0
    vstart = 55
    tslutt = 5
    dt = 0.01

    g = 9.81
    k = 196.2

    t = tstart
    v = vstart

    while t <= tslutt:
        t = t + dt
        v = v + dt * (g - k/m*v)

    return v


m_start = 65
dm = 0.1
m = m_start
while f(m) < 4:
    m = m + dm

print(m-m_start)