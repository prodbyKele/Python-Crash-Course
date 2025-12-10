rivers = {
    'selegua' : 'huehue',
    'san juan' : 'aguacatan',
    'rio negro' : 'sacapulas'
}

for river, territory in rivers.items():
    print(f'The {river.title()} runs through {territory.title()}')
    
for river in rivers.keys():
    print(river.title())
    
for territory in rivers.values():
    print(territory.title())