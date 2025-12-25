sandwich_orders = ['butter', 'sardine', 'burger','bread']
finished_sandwiches = []

while sandwich_orders:
    current_sandwich = sandwich_orders.pop(0)
    print(f"I made your {current_sandwich} sandwich.")
finished_sandwiches.append(current_sandwich)

print("\nThe following sandwiches were made:")
for sandwich in finished_sandwiches:
    print(sandwich)



sandwich_orders = [
    'pastrami','butter','pastrami','sardine','pastrami','burger'
]
finished_sandwiches = []
print("sorry, the deli has ran out of pastrami.\n")

while 'pastrami' in sandwich_orders:
    sandwich_orders.remove('pastrami')
while sandwich_orders:
    current_sandwich = sandwich_orders.pop(0)
    print(f"I made your {current_sandwich} sandwich.")

finished_sandwiches.append(current_sandwich)
print("\nThe following sandwiches were made:")
for sandwich in finished_sandwiches:
    print(sandwich)