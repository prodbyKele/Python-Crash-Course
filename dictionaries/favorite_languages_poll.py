people = ['kele', 'ema', 'freidh', 'chepe', 'tambito', 'sarah', 'phil']

favorite_languages = {
    'jen': 'python',
    'sarah': 'c',
    'edward': 'rust',
    'phil': 'python',
    }

for person in people:
    if person in favorite_languages.keys():
        print(f'Thank you {person.title()} for taking the poll!')
    else:
        print(f'{person.title()}, please take the poll')