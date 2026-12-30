for numero in range(1 , 11):
    print(numero)

print()
tabla = int(input("Que tabla quieres? "))

for numero in range(1, 11):
    resultado = tabla * numero
    print(tabla, "x", numero, "=", resultado)


import time


print("Empezando cuenta regresiva")
for numero in range (10 , 0, -1):
    print(numero)
    time.sleep(1)

print("Despegue")



