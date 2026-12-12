# Comparación entre Programación Tradicional y POO en Python

**Estudiante:** Diana Veronica Tubay León 
**Asignatura:** Programación Orientada a Objetos  
**Semana:** 3

## Descripción

Este proyecto implementa un pequeño sistema para registrar y mostrar los datos
básicos de una mascota (nombre, especie y edad) con dos enfoques de programación.

### Programación tradicional

El archivo `programacion_tradicional/tradicional.py` utiliza funciones y variables
para solicitar los datos por teclado y mostrar la información. No define clases.

Para ejecutarlo desde la raíz del proyecto:

```bash
python programacion_tradicional/tradicional.py
```

### Programación orientada a objetos

La clase `Mascota`, definida en `programacion_poo/mascota.py`, agrupa los atributos
`nombre`, `especie` y `edad`, junto con los métodos `mostrar_informacion()` y
`hacer_sonido()`. El archivo `programacion_poo/main.py` crea dos mascotas y ejecuta
sus métodos.

Para ejecutar el programa desde la raíz del proyecto:

```bash
python programacion_poo/main.py
```

## Reflexión

En la programación tradicional, los datos se manejan mediante variables y se
procesan con funciones. Este enfoque es directo para un problema pequeño, aunque
al crecer el programa puede resultar más difícil mantener relacionados los datos
de cada mascota y sus operaciones.

En la programación orientada a objetos, cada instancia de `Mascota` reúne sus
propios atributos y comportamientos. La clase abstrae los detalles de una mascota
y permite crear y gestionar varias instancias de una forma organizada y reutilizable.
Ambos programas resuelven el mismo problema, pero la POO facilita la extensión
del sistema cuando se agregan más mascotas o comportamientos.

## Estructura del proyecto

```text
.
├── programacion_tradicional/
│   └── tradicional.py
├── programacion_poo/
│   ├── main.py
│   └── mascota.py
└── README.md
```