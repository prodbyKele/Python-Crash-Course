mexican_friend = {
    'first_name' : 'paula',
    'last_name' : 'gomez',
    'age' : 23,
    'city' : 'puebla',
    }

#USING .values(), también se usa .key() o ninguno
# for data in mexican_friend.values():
#     print(data)

#USING .items()
for data, info in mexican_friend.items():
    print(f'{data} : {info}')