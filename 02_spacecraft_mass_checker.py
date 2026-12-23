# Exercise 2 - Explorer-1 mass calculator
# Define variables
satellite_name = input("Enter satellite name:")

payload_mass = float(input("Enter payload mass (kg):"))

structure_mass = float(input("Enter structure mass (kg):"))

battery_mass = float(input("Enter battery mass (kg):"))

solar_panel_mass = float(input("Enter solar panel mass (kg):"))

total_sc_mass = payload_mass + structure_mass + battery_mass + solar_panel_mass 

print("\nSPACECRAFT SUMMARY")
print("-------------------------")
print(f"Satellite: {satellite_name}")
print(f"Total spacecraft mass: {total_sc_mass:.2f} kg")