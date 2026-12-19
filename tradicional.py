"""
Programa 1: Programación Tradicional
Sistema de gestión de mascotas usando solo variables y funciones
(sin clases ni objetos).
"""


def registrar_mascota():
    """Solicita por teclado los datos de la mascota y los devuelve."""
    nombre = input("Nombre de la mascota: ").strip()
    especie = input("Especie (perro, gato, etc.): ").strip()

    # Se repite la pregunta hasta que la edad sea un número entero válido
    while True:
        try:
            edad = int(input("Edad (en años): "))
            if edad < 0:
                print("La edad no puede ser negativa. Intente de nuevo.")
                continue
            break
        except ValueError:
            print("Debe ingresar un número entero. Intente de nuevo.")

    return nombre, especie, edad


def mostrar_mascota(nombre, especie, edad):
    """Muestra la información de la mascota de forma organizada."""
    print("\n===== INFORMACIÓN DE LA MASCOTA =====")
    print(f"Nombre : {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad   : {edad} año(s)")
    print("=====================================")


def main():
    """Función principal: controla el flujo del programa."""
    print("--- Gestión de mascotas (Programación Tradicional) ---\n")

    # Los datos se guardan en variables simples
    nombre, especie, edad = registrar_mascota()

    # Se pasan las variables a la función que muestra los datos
    mostrar_mascota(nombre, especie, edad)


# Punto de entrada del programa
if __name__ == "__main__":
    main()
