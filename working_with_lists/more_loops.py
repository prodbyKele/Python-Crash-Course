my_foods = ['pizza', 'kakik', 'pulique', 'arroz frito']
friend_foods = my_foods[:]

my_foods.append('Tiramisu')
friend_foods.append('Asado')

print('My favorite foods are:')
for foods in my_foods:
  print(foods)

print('\nMy friend\'s favorite foods are:')
for foods in friend_foods:
  print(foods)