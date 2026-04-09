print("hola mundo")
#hola mundo comentario
car = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 2024
}

print(car.get("model"))
car.update({"color": "red"})
car.pop("model")
print(car)

number = int(input("ingrese el numero: "))
if (number > 0):
    print("El numero es positivo")
elif (number < 0):
    print("El numero es negativo")
score = 75
if score >= 90:
    print("A")
elif score >= 80:
    print("B")
elif score >= 70:
    print("C")
elif score >= 60:
    print("D")
else:
    print("F")


a = 200
b = 33
if b > a:
    print("b es mayor que a ")
elif a == b:
    print("a y b son iguales")
else:
    print("a es mayor que b")

value = int(input("ingresa tu edad "))
if value >= 18:
    print("Eres mayor de edad")
elif value < 13:
    print("Eres un niño")
else:
    print("Eres un adolescente")
