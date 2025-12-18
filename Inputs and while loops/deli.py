sandwich_orders = ['tuna', 'pastrami', 'mediterraneo', 'pastrami', 'turkey', 'pastrami']
finished_sandwiches = []

print('The deli has run out of pastrami. :(\n')
while 'pastrami' in sandwich_orders:
    sandwich_orders.remove('pastrami')

while sandwich_orders:
    current_order = sandwich_orders.pop()
    
    print(f'I made your {current_order}. :)')
    finished_sandwiches.append(current_order)
    
print('\n--- Sandwiches made ---')
for sandwich in finished_sandwiches:
    print(sandwich.title())