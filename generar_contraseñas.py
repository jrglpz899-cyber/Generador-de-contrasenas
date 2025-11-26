import random            # Importa la libreria random para generar valores aleatorios
import string            # Importa string para acceder a letras, numeros y simbolos predefinidos

# Funcion que genera una contrasena aleatoria

def generar_contrasena(longitud=16):      # La funcion recibe la longitud deseada de la contrasena
    # Conjunto de caracteres que se usaran para formar la contrasena
    # Incluye letras mayusculas, minusculas, numeros y simbolos
    caracteres = (
        string.ascii_letters +   # abc-xyz + ABC-XYZ
        string.digits +          # 0123456789
        string.punctuation       # Simbolos como !@#$%^&*()
    )

    # ''.join(...) une todos los caracteres seleccionados en un solo string
    # random.choice() escoge un caracter al azar del conjunto 'caracteres'
    contraseña = ''.join(random.choice(caracteres) for _ in range(longitud))

    return contraseña            # Devuelve la contrasena generada

def main():
    print("\n Generador de Contraseñas Seguras \n")  # Titulo del programa

    try:
        # Pide al usuario cuantos caracteres quiere que tenga la contrasena
        longitud = int(input("Ingresa la longitud de la contraseña (ej. 12–20): "))

        # Llama a la funcion que genera la contraseña
        contraseña = generar_contrasena(longitud)

        # Muestra la contraseña final
        print("\nTu contraseña generada es:")
        print(contraseña)

    except ValueError:
        # Se ejecuta si el usuario escribe algo que NO es un numero
        print("Error: debes ingresar un número válido.")

# Esto permite ejecutar el programa solo cuando se abre este archivo
# No se ejecuta si lo importas en otro archivo

if __name__ == "__main__":
    main()     # Llama a la función principal
