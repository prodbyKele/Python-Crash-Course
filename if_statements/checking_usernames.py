current_users = ['kele', 'chepe', 'goga', 'ema', 'freidh']

new_users = ['chepe', 'ana', 'emm', 'andres', 'goga']

for user in new_users:
    if user in current_users.low :
        print(f'Sorry, the username "{user}" is already taken, try a different one :)')
    else:
        print(f'Username "{user}" is available :)')