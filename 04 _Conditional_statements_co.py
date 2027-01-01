# Exercise 4 - Conditional statements_continued

satellite_name = input("Enter satellite name:")

payload_mass = float(input("Enter payload mass (kg):"))

structure_mass = float(input("Enter structure mass (kg):"))

battery_mass = float(input("Enter battery mass (kg):"))

solar_panel_mass = float(input("Enter solar panel mass (kg):"))

total_sc_mass = payload_mass + structure_mass + battery_mass + solar_panel_mass 

maximum_mass = 15.0 #kg

print("\nSPACECRAFT SUMMARY")
print("--------------------")
print(f'Total spacecraft mass: {total_sc_mass:.2f} kg')

if(total_sc_mass<maximum_mass):
    print("Spacecraft mass: ACCEPTABLE")
else:
    print("Spacecraft mass: UNACCEPTABLE")
    print("Maximum allowable mass:", maximum_mass)
