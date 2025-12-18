favorite_places = {
    'kele' : ['acatenango', 'atitlan', 'huehue'],
    'fanny' : ['aguacatan', 'huehue'],
    'sofi' : ['panajachel', 'spain']
}

for name, places in favorite_places.items():
    print(f'\n{name.title()}\'s favorite places are:')
    for place in places:
        print(f'\t{place.title()}')