''' Scope '''

enemies = 1

def increase_enemies():
    enemies = 2
    print(f"Enemies inside function: {enemies}")

increase_enemies()
print(f"Enemies outside function: {enemies}")

# local scope . This code will bring an error because we are trying to print something out of the scope
def drink_potion():
    potion_strength = 2
    print(potion_strength)

drink_potion()
# you can only print within the scope and not outside the scope
print(potion_strength)


# global scope.
# the difference between the local and the global scope is simply where you define your variables
player_health = 10
def drink_potion():
    potion_strength = 2
    print(player_health)

drink_potion()    