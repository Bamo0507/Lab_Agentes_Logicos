from itertools import product


COLORS = ["azul", "rojo", "purpura", "blanco", "negro", "verde"]

# Todos los secretos posibles
def generate_all_combinations():
    return list(product(COLORS, repeat=4))


def count_colors(combination):
    color_count = {}

    for color in combination:
        if color not in color_count:
            color_count[color] = 0

        color_count[color] += 1

    return color_count

# Respuesta x intento, colores correctos y en la posición correcta, y colores que sean parte del secret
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


combinations = generate_all_combinations()
print(f"Cantidad de posibilidades: {len(combinations)}")

secret = ("azul", "rojo", "verde", "negro")
guess = ("azul", "verde", "rojo", "blanco")

feedback = get_feedback(secret, guess)
print(f"Feedback: {feedback}")