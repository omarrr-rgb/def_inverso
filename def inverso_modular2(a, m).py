def inverso_modular(a, m):
    m0 = m
    x0, x1 = 0, 1

    while a > 1:
        q = a // m
        a, m = m, a % m
        x0, x1 = x1 - q * x0, x0

    if x1 < 0:
        x1 += m0

    return x1


a = 2689    
m = 3120

print("Inverso modular:", inverso_modular(a, m))