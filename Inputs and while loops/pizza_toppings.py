prompt = 'Enter the toppings that you want to add to your pizza: '
prompt += 'Enter \'quit\' if you want to stop adding toppings.'

active = True
while active:
    topping = input('Enter the topping that you want to add to your pizza: ')
    
    if topping == 'quit':
        active = False
    else:
        print(f'I\'m adding {topping} to your pizza :)')