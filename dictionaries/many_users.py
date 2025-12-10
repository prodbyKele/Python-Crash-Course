users = {
    'aeinstein' : {
        'first' : 'albert',
        'last' : 'einstein',
        'location' : 'princeton',   
    },
    
    'mcure' : {
        'first' : 'marie',
        'last' : 'curie',
        'location' : 'paris',   
    }
}

for username, user_info in users.items():
    print(f'\nUsername: {username}')
    full_name = f'{user_info['first'].title()} {user_info['last'].title()}'
    location = user_info['location'].title()
    
    print(f'\t{full_name}')
    print(f'\t{location}')