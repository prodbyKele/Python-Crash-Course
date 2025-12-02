# INITIAL LIST OF MOTORCYCLES
# motorcycles = ['honda', 'yamaha', 'suzuki']
# print(motorcycles)

# MODIFYING AN ELEMENT FROM THE LIST
# motorcycles[0] = 'ducati'
# print(motorcycles)

# ADDING AN ELEMENET TO THE END OF THE LIST
# motorcycles.append('kawasaki')
# print(motorcycles)

motorcycles = []
motorcycles.append('honda')
motorcycles.append('yamaha')
motorcycles.append('suzuki')

# INSERTING AN ELEMENT TO A SPECIFIC POSITION IN THE LIST
motorcycles.insert(0, 'ducati')
print(motorcycles)

# # REMOVING AN ELEMENT FROM THE LIST
# del motorcycles[2]
# print(motorcycles)

# del motorcycles[1]
# print(motorcycles)

# # REMOVING AN ELEMENT USING THE POP() METHOD
# popped_motorcycles = motorcycles.pop()
# print(motorcycles)
# print(popped_motorcycles)
# print(f'The last motorcycle I owned was a {popped_motorcycles.title()}.')

#USING THE ELEMENT REMOVED WITH THE POP() METHOD
# first_owned = motorcycles.pop(0)
# print(f'The first moptorcycle I owned was a {first_owned.title()}.')

#REMOVING AN ELEMENT BY VALUE
# motorcycles.remove('suzuki')
# print(motorcycles)

too_expensive = 'yamaha'
motorcycles.remove(too_expensive)
print(motorcycles)
print(f'\nA {too_expensive.title()} is too expensive for me.')
