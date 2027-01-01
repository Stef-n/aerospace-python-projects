# Exercise 3 - Conditional statements
maximum_mass = 12.0
total_mass = float(input("Enter total mass (kg):"))
if total_mass <= maximum_mass:
    print("Spacecraft mass: ACCEPTABLE")
else:
    print("Spacecraft mass: UNACCEPTABLE \n")
    print(f'Maximum allowable mass:{maximum_mass}' )

