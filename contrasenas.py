while True:
    clave = input("Escribe una contraseña de prueba (o 'salir'):")

    if clave == "salir":
        print("Mision terminada 🛡️")
        break
    

    puntos = 0

    if len(clave) >= 8:
        puntos = puntos + 1
        print("✅ Tiene 8 o mas caracteres")
    else:
        print("❌ Muy corta, minimo 8")
    

    if any(c.isdigit() for c in clave):
        puntos = puntos + 1
        print("✅ Tiene un numero")
    else:
        print("❌ Le falta un numero")

    if any(c.isupper() for c in clave):
        puntos = puntos + 1
        print("✅ Tiene una mayuscula")
    else:
        print("❌ Le falta una mayuscula")

    print("Puntos:", puntos)
    print()