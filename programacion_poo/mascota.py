class Mascota:
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def hacer_sonido(self):
        if self.especie.lower() == "perro":
            return "¡Guau!"
        elif self.especie.lower() == "gato":
            return "¡Miau!"
        else:
            return "Sonido no definido para esta especie."

    def mostrar_informacion(self):
        return (
            f"Nombre: {self.nombre}\n"
            f"Especie: {self.especie}\n"
            f"Edad: {self.edad} años"
        )