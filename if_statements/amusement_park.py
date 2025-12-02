# age = 12
# if age < 4:
#     print('You do not pay anything!')
# elif age < 18:
#     print('You pay 25$')
# else:
#     print('You pay 40$')

age = 77
if age < 4:
    price = 0
elif age < 18:
    price = 25
elif age < 65:
    price = 40
else:
    price = 20
    
print(f"Your entrace price is ${price} :)")