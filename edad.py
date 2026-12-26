edad = int(input("Que edad tienes? "))

if edad >= 65: 
    print("Eres de la tercera edad")
elif edad < 13:
    print("Eres un niño")
elif edad >= 18:
    print("Eres mayor de edad")
else: 
    print("Eres menor de edad")