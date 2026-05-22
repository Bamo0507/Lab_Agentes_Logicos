# --------------------------------------------
# Bryan Alberto Martínez Orellana - 23542
# Adriana Sophia Palacios Contreras - 23044
# --------------------------------------------
from itertools import product, combinations

from logic import Symbol, And, Or, Not


COLORS = ["azul", "rojo", "purpura", "blanco", "negro", "verde"]
POSITIONS = 4

# Representación en lógica proposicional
SYMBOLS = {
    (position, color): Symbol(f"pos{position}_{color}")
    for position in range(POSITIONS)
    for color in COLORS
}

# Todos los secretos posibles (6^4 = 1296)
def generate_all_combinations():
    return list(product(COLORS, repeat=POSITIONS))

# Convierte una combinación en un modelo manejable por la logica proposicional
def model_of(combination):
    model = {}
    for position in range(POSITIONS):
        for color in COLORS:
            model[SYMBOLS[(position, color)].name] = (combination[position] == color)
    return model


# Sentencia AND para validar si se cumple la combinación
def combination_sentence(combination):
    return And(*[
        SYMBOLS[(position, combination[position])]
        for position in range(POSITIONS)
    ])

# Reglas del juego
def base_knowledge():
    clauses = []
    for position in range(POSITIONS):
        clauses.append(Or(*[SYMBOLS[(position, color)] for color in COLORS]))
        for first_color, second_color in combinations(COLORS, 2):
            clauses.append(
                Not(And(SYMBOLS[(position, first_color)], SYMBOLS[(position, second_color)]))
            )
    return And(*clauses)



# Feedback del juego
def count_colors(combination):
    color_count = {}

    for color in combination:
        if color not in color_count:
            color_count[color] = 0

        color_count[color] += 1

    return color_count


# Respuesta x intento: fichas en posición correcta, y fichas con color correcto
# pero en posición incorrecta.
def get_feedback(secret, guess):
    colors_correct_position = 0

    for position in range(len(secret)):
        secret_color = secret[position]
        guess_color = guess[position]

        if secret_color == guess_color:
            colors_correct_position += 1

    secret_color_count = count_colors(secret)
    guess_color_count = count_colors(guess)

    correct_color_appearances = 0

    for color in COLORS:
        color_in_secret = secret_color_count.get(color, 0)
        color_in_guess = guess_color_count.get(color, 0)

        correct_color_appearances += min(color_in_secret, color_in_guess)

    correct_color_wrong_position = correct_color_appearances - colors_correct_position

    return colors_correct_position, correct_color_wrong_position


def feedback_clause(guess, feedback, candidates):
    consistent_combinations = [
        candidate for candidate in candidates
        if get_feedback(candidate, guess) == feedback
    ]
    return Or(*[
        combination_sentence(combination)
        for combination in consistent_combinations
    ])


# Descurbir secret en base a logica proposicional
def solve_mastermind(secret):
    candidates = generate_all_combinations()

    # El agente arranca conociendo solo las reglas del juego.
    knowledge = base_knowledge()

    attempts = 0
    search_space_sizes = [len(candidates)]

    while True:
        guess = candidates[0]
        attempts += 1

        feedback = get_feedback(secret, guess)

        if feedback == (POSITIONS, 0):
            return attempts, search_space_sizes

        # Se acumulan escenarios y se va actualizando la base de conocimiento
        knowledge = And(knowledge, feedback_clause(guess, feedback, candidates))

        # El espacio de búsqueda son los modelos (combinaciones) que satisfacen
        # toda la base de conocimiento.
        candidates = [
            candidate for candidate in candidates
            if knowledge.evaluate(model_of(candidate))
        ]
        search_space_sizes.append(len(candidates))

# Test
combinations_count = len(generate_all_combinations())
print(f"Cantidad de posibilidades: {combinations_count}")

secret = ("azul", "rojo", "azul", "negro")

attempts, search_space_sizes = solve_mastermind(secret)
print(f"Intentos necesarios: {attempts}")
print(f"Espacio de busqueda por intento: {search_space_sizes}")
