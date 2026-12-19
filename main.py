"""
Programa 2: Programación Orientada a Objetos
Archivo principal: crea objetos de la clase Mascota y ejecuta sus métodos.
"""

from mascota import Mascota


def main():
    print("--- Gestión de mascotas (Programación Orientada a Objetos) ---")

    # Creación de objetos (instancias) de la clase Mascota
    mascota1 = Mascota("Firulais", "Perro", 3)
    mascota2 = Mascota("Michi", "Gato", 2)

    # Ejecución de los métodos de cada objeto
    mascota1.mostrar_informacion()
    mascota1.hacer_sonido()

    mascota2.mostrar_informacion()
    mascota2.hacer_sonido()


# Punto de entrada del programa
if __name__ == "__main__":
    main()
