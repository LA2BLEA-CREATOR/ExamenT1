import random

# ===============================

# ===============================
class Entrenador:
    def __init__(self, nombre):
        self.nombre = nombre


class Pokemon:
    def __init__(self, nombre):
        self.nombre = nombre
        self.max_ataque = random.randint(20, 100)
        self.vida_max = random.randint(150, 400)
        self.vida_actual = self.vida_max

    def recuperar(self):
        self.vida_actual = self.vida_max


# ===============================

# ===============================
entrenador1 = None
pokemon1 = None
entrenador2 = None
pokemon2 = None


# ===============================

# ===============================
def crearEntrenadorPokemon(num):
    global entrenador1, pokemon1, entrenador2, pokemon2

    if num == 1:
        print("\n=== Crear su Entrenador y Pokémon ===")
        nombre_entrenador = input("Nombre del entrenador: ")
        nombre_pokemon = input("Nombre del Pokémon: ")
        entrenador1 = Entrenador(nombre_entrenador)
        pokemon1 = Pokemon(nombre_pokemon)

        print(f"\n{entrenador1.nombre} ha elegido a {pokemon1.nombre}")
        print(f"Ataque máximo: {pokemon1.max_ataque}")
        print(f"Vida máxima: {pokemon1.vida_max}")

    elif num == 2:
        print("\n=== Crear Entrenador Rival y Pokémon ===")
        nombre_entrenador = input("Nombre del entrenador: ")
        nombre_pokemon = input("Nombre del Pokémon: ")
        entrenador2 = Entrenador(nombre_entrenador)
        pokemon2 = Pokemon(nombre_pokemon)

        print(f"\n{entrenador2.nombre} ha elegido a {pokemon2.nombre}")
        print(f"Ataque máximo: {pokemon2.max_ataque}")
        print(f"Vida máxima: {pokemon2.vida_max}")


def valorDeAtaque(num):
    if num == 1:
        return random.randint(0, pokemon1.max_ataque)
    elif num == 2:
        return random.randint(0, pokemon2.max_ataque)


def defender(num, ataque):
    global pokemon1, pokemon2

    dado = random.randint(1, 6)  # posibilidad de esquivar
    if dado == 6:
        print("¡El ataque fue esquivado!")
        ataque = 0

    if num == 1:  # defiende jugador
        pokemon1.vida_actual -= ataque
        if pokemon1.vida_actual < 0:
            pokemon1.vida_actual = 0
        return pokemon1.vida_actual

    elif num == 2:  # defiende rival
        pokemon2.vida_actual -= ataque
        if pokemon2.vida_actual < 0:
            pokemon2.vida_actual = 0
        return pokemon2.vida_actual


# ===============================

# ===============================
def main():
    global pokemon1, pokemon2
    victorias = 0
    derrotas = 0

    
    crearEntrenadorPokemon(1)

    while True:
        print("\n===== MENÚ =====")
        print("P - Pelear")
        print("F - Finalizar juego")
        opcion = input("Elija una opción: ").upper()

        if opcion == "F":
            print("\n=== Fin del juego ===")
            print(f"Entrenador: {entrenador1.nombre}")
            print(f"Pokémon: {pokemon1.nombre}")
            print(f"Ataque máximo: {pokemon1.max_ataque}")
            print(f"Vida máxima: {pokemon1.vida_max}")
            print(f"Encuentros ganados: {victorias}")
            print(f"Encuentros perdidos: {derrotas}")
            break

        elif opcion == "P":
            
            pokemon1.recuperar()

            
            crearEntrenadorPokemon(2)
            pokemon2.recuperar()

            
            turno = 1
            while pokemon1.vida_actual > 0 and pokemon2.vida_actual > 0:
                print(f"\n--- Turno {turno} ---")

                
                ataque1 = valorDeAtaque(1)
                print(f"{pokemon1.nombre} ataca con {ataque1}")
                defender(2, ataque1)
                print(f"{pokemon2.nombre} tiene {pokemon2.vida_actual} de vida")

                if pokemon2.vida_actual <= 0:
                    print(f"\n¡{entrenador1.nombre} y {pokemon1.nombre} GANAN!")
                    victorias += 1
                    break

                
                ataque2 = valorDeAtaque(2)
                print(f"{pokemon2.nombre} ataca con {ataque2}")
                defender(1, ataque2)
                print(f"{pokemon1.nombre} tiene {pokemon1.vida_actual} de vida")

                if pokemon1.vida_actual <= 0:
                    print(f"\n¡{entrenador2.nombre} y {pokemon2.nombre} GANAN!")
                    derrotas += 1
                    break

                turno += 1



main()
