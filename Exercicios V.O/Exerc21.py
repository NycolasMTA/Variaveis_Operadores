import math

a = float(input("Digite o lado a: "))
b = float(input("Digite o lado b: "))
c = float(input("Digite o lado c: "))

classificacao = {
    (a == b == c): "Equilátero",
    ((a == b) + (a == c) + (b == c) == 1): "Isósceles",
    (len({a, b, c}) == 3): "Escaleno"
}

tipo = classificacao[True]

s = (a + b + c) / 2
area = math.sqrt(s * (s - a) * (s - b) * (s - c))

print(f"Tipo: {tipo}")
print(f"Área: {area:.2f}")