import random

def weighted_choice(options, weights):
    return random.choices(options, weights=weights, k=1)[0]
