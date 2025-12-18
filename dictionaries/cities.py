cities = {
    'huehue' : {
                'country' : 'guatemala',
                'population' : 500000,
                'fact' : 'It has lots of mountains',
                },
    'xela' : {
                'country' : 'guatemala',
                'population' : 500000,
                'fact' : 'It has a volcano',
                },
    'quiche' : {
                'country' : 'guatemala',
                'population' : 500000,
                'fact' : 'It has lots of rivers',
                },
}

for city, information in cities.items():
    print(city.title())
    for data, info in information.items():
        if type(info) == int:
            info = str(info)
        print(f'{data.title()} : {info.capitalize()}')
    print('\n')