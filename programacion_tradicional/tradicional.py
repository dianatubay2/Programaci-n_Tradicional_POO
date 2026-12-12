def registrar_mascota():
    print("Ingrese los datos de la mascota:")
    nombre = input("Nombre: ")
    especie = input("Especie: ")
    edad = int(input("Edad: "))
    return nombre, especie, edad


def mostrar_informacion(nombre, especie, edad):
    print("\nInformación de la mascota registrada:")
    print(f"Nombre: {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad: {edad} años")


if __name__ == "__main__":
    nombre, especie, edad = registrar_mascota()
    mostrar_informacion(nombre, especie, edad)