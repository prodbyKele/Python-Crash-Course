pizzas = ['5 Carnes', 'Hawaiana', 'Deluxe']

friend_pizzas = pizzas[:]

pizzas.append('Camaron')
friend_pizzas.append('Tradicional')

print('My favorite pizzas are:')
for pizza in pizzas:
  print(pizza)

print('\nMy friend\'s favorite pizzas are:')
for pizza in friend_pizzas:
  print(pizza)