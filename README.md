Descripción de los programas

Este proyecto resuelve el mismo problema con dos enfoques distintos: registrar y mostrar la información básica de una mascota (nombre, especie y edad).

Programa 1: Programación Tradicional (programacion_tradicional/tradicional.py)

Programa en Python que usa únicamente variables y funciones, sin clases ni objetos. La función registrar_mascota() solicita los datos por teclado (validando que la edad sea un número entero), mostrar_mascota() imprime la información de forma organizada y main() controla el flujo del programa.

Programa 2: Programación Orientada a Objetos (programacion_poo/)

Programa dividido en dos archivos:

mascota.py: define la clase Mascota con los atributos nombre, especie y edad, y los métodos mostrar_informacion() y hacer_sonido().
main.py: crea dos objetos de la clase Mascota y ejecuta sus métodos para mostrar la información y el sonido de cada uno.

Se evidencian los conceptos de clase, objeto, atributos, métodos y abstracción (la clase modela solo lo esencial de una mascota y oculta el detalle de cómo se decide su sonido).
Estructura del proyecto
.
├── programacion_tradicional/
│   └── tradicional.py
├── programacion_poo/
│   ├── main.py
│   └── mascota.py
└── README.md
Reflexión: diferencias entre Programación Tradicional y POO

Al desarrollar ambos programas noté que, para un problema tan pequeño, los dos enfoques funcionan y producen el mismo resultado. La diferencia está en cómo se organiza el código.

En la programación tradicional, los datos (nombre, especie y edad) son variables sueltas que se pasan de una función a otra. Es un enfoque directo y rápido de escribir, ideal para programas pequeños. Sin embargo, si quisiera manejar varias mascotas tendría que crear más variables o listas y pasar muchos parámetros a las funciones, lo que se vuelve difícil de mantener.
En conclusión, la programación tradicional es suficiente para tareas sencillas, mientras que la POO ofrece mejor organización y escalabilidad cuando el programa crece o se necesita representar varias entidades del mundo real.
