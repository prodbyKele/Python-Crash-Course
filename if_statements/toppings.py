available_toppings = ('mushrooms', 'olives', 'green peppers', 'pepperoin', 
'pineapple', 'extra cheese') #Using a TUPLE so it can not be modified. 

requested_topping = ['mushrooms', 'french fries', 'extra cheese']

#USING IF TO VERIFY EVERYTHING
# if requested_topping != 'anchovies':
#     print('Hold the anchovies!')

# if 'mushrooms' in requested_topping:
#     print('Adding mushrooms')

# if 'pepperoni' in requested_topping:
#     print('Adding pepperoni')

# if 'extra cheese' in requested_topping:
#     print('Adding extra cheese')

# #CHECKING FOR SPECIAL ITEMS
# for topping in requested_topping:
#     if topping == 'green peppers':
#         print(f'Sorry, we\'re ran out of {topping}' )
#     else:
#         print(f'Adding {topping} to your pizza!')
    
# print('\nFinished making your pizza! :)')

#CHECKING EMPTINESS IN A LIST
# if requested_topping:
#     for topping in requested_topping:
#         print(f'Adding {topping} to your pizza! :)')
#     print('Finished making your pizza :)')
# else:
#     print('Are you sure that you want a plain pizza?')
    
#USING MULTIPLE LISTS
for topping in requested_topping:
    if topping in available_toppings:
        print(f'Adding {topping} to you pizza! :)')
    else:
        print(f'We\'re sorry, we don\'t have {topping} :(')
print('\nFinished making your pizza! :D')