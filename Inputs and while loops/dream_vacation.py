users = {}
prompt = 'If you could visit one place in the world, where would you go? '

poll_active = True
while poll_active:
    name = input('Enter your name: ')
    answer = input(prompt)
    
    users[name] = answer
    
    repeat = input('Would you like to add another place? ')
    if repeat.lower() == 'no':
        poll_active = False
        
print('\n--- ANSWERS ---')
for name, answer in users.items():
    print(f'{name.title()} would like to go to {answer.title()}')