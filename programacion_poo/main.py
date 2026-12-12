from mascota import Mascota

if __name__ == "__main__":
    mascota1 = Mascota("Rex", "Perro", 3)
    print(mascota1.mostrar_informacion())
    print(f"Sonido: {mascota1.hacer_sonido()}\n")

    mascota2 = Mascota("Mimi", "Gato", 2)
    print(mascota2.mostrar_informacion())
    print(f"Sonido: {mascota2.hacer_sonido()}\n")