import random


ranks = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]

player = random.choice(ranks), random.choice(ranks)
first_set = player
second_card = random.choice(ranks)
third_card = random.choice(ranks)
fourth = random.choice(ranks)
fifth = random.choice(ranks)

first_round = sum(first_set)

print(f"Player cards: {first_set}, total: {first_round}")

if first_round < 21:
    print("Pulling 1 card")
    second_card = random.choice(ranks)
    print(second_card)
    total_second_round = sum(first_set, second_card)
    print(total_second_round)


