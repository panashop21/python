X = int(input())
N = int(input())

acumulado = 0

for _ in range(N):
    P = int(input())
    disponible = X + acumulado
    acumulado = disponible - P


print(X + acumulado)