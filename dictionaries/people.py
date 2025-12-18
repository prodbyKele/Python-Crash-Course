mexican_friend = {
    'first_name' : 'paula',
    'last_name' : 'gomez',
    'age' : 23,
    'city' : 'puebla',
    }

argentinian_friend = {
    'first_name' : 'candela',
    'last_name' : 'fons',
    'age' : 22,
    'city' : 'eseiza',
    }

colombian_friend = {
    'first_name' : 'jeferson',
    'last_name' : 'roblero',
    'age' : 22,
    'city' : 'cucuta',
    }

salvadorian_friend = {
    'first_name' : 'eduardo',
    'last_name' : 'romero',
    'age' : 22,
    'city' : 'san salvador',
}

spanish_friend = {
    'first_name' : 'sofia',
    'last_name' : 'caldeorn',
    'age' : 20,
    'city' : 'badajoz'
}

people = [mexican_friend, argentinian_friend, colombian_friend, salvadorian_friend, spanish_friend]

for person in people:
    print(f'\n')
    for data, info in person.items():
        print(f'{data.title()} : {info}')