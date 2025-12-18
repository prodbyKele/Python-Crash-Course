import os
prompt = '\nWe need your age to calculate your ticket price... '

active = True
while active:
    print(prompt)
    age = int(input('Enter your age: '))
    
    if age < 3:
        print('\nYour ticket is free')
        
        
    elif age < 12:
        print('\nYour ticket is $10')
        
    
    else:
        print('\nYour ticket is $15')
    
    input('\nPress ENTER')    
    os.system('cls')