quieren_mis_datos = [
    "hackers",
    "mi provedor de internet",
    "anunciantes",
    "motores de busqueda y redes sociales",
    "sitios web que visito",
]

print("Quien quiere mis datos personales?")
for numero, quien in enumerate(quieren_mis_datos, start=1):
    print(numero, ".", quien)

print("Total:", len(quieren_mis_datos))
print("la clave es decidir conscientemente.")

print("El primero:", quieren_mis_datos[0])
print("El ultimo:", quieren_mis_datos[-1])
quieren_mis_datos.append("apps gratis")
print("Ahora son:", len(quieren_mis_datos))
print(quieren_mis_datos)
print("El nuevo ultimo:", quieren_mis_datos[-1])
print(quieren_mis_datos[2])