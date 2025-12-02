#Guest list
guests = ['andres', 'tomas', 'leon']

print(f'I would like to invite {guests[-1].title()} to dinner because he is my dad and I love him')

message = 'I would like to invite {} because he is my grandpa and I did not meet him while he was alive.'
print(message.format(guests[1].title()))

print('I would like to invite '+guests[0].title()+' to dinner because he is my greatgrandpa and I would like to know more about him')

#Changing guest list
print(f'\nSadly, {guests[1].title()} is not available on the dinner\'s date.\n')

guests[1] = 'domingo'
print(f'I would like to invite {guests[-1].title()} to dinner because he is my dad and I love him')

message = 'I would like to invite {} because he is my grandpa and he is still alive.'
print(message.format(guests[1].title()))

print('I would like to invite '+guests[0].title()+' to dinner because he is my greatgrandpa and I would like to know more about him')

#More guests
print("\nGood news! I found a bigger table so there's room for more guests.\n")

guests.insert(0, 'Maria')
guests.insert(2, 'Josefa')
guests.append('Ana')

print('I would like to invite '+guests[0]+' to dinner because she was my greatgrandma and I would love to share with her.')
print(f'I would love to have {guests[2]} because she is my grandma and I miss her a lot.')
print(f'I would be happy to have {guests[-1]} because she is my mother.')

#Shrinking guest list
print('\nUnfortunately, there are sad news, I will be able to receive only 2 people :(\n')

print(f'Sorry {guests.pop()}, I can\'t invite you to dinner.')
print(f'Sorry {guests.pop().title()}, I can\'t invite you to dinner.')
print(f'Sorry {guests.pop().title()}, I can\'t invite you to dinner.')
print(f'Sorry {guests.pop()}, I can\'t invite you to dinner.')

print(f'\nDear, {guests[0]} I am happy to let you know that you are still invited to dinner')
print(f'Dear, {guests[1].title()} I am happy to let you know that you are still invited to dinner')

del guests[1]
del guests[0]

print(guests)
print(f'\nThe amount of people I am inviting to dinner is {len(guests)}')