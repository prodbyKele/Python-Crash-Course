pet_1 = {
    'kind' : 'dog',
    'owner' : 'kele',
}

pet_2 = {
    'kind' : 'cat',
    'owner' : 'fanny',
}

pet_3 = {
    'kind' : 'parrot',
    'owner' : 'valeska',
}

pets = [pet_1, pet_2, pet_3]

for pet in pets:
    print('\n')
    for kind, owner in pet.items():
        print(f'{kind.title()} : {owner.title()}')