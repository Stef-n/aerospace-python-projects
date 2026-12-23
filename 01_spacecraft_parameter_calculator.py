# Exercise 1
# Define variables
Satellite_name = "Explorer-1"
Orbit_altitude = 550 #km
Payload_mass = 4.5 #kg
Structure_mass = 3.2 #kg
Battery_mass = 2.1 #kg
Solar_p_mass = 1.2 #kg
Earth_radius = 6371 #km


# Calculate Total mass
Total_spacecraft_mass = Payload_mass + Structure_mass + Battery_mass + Solar_p_mass

# Calculate Orbital radius
Orbital_radius = Orbit_altitude + Earth_radius

print('SPACECRAFT SUMMARY') 
print("***********")
print("Satellite:", Satellite_name)
print("Orbit altitude:", Orbit_altitude, 'km')
print("Orbital radius:", Orbital_radius, 'km')
print(f'Total spacecraft mass: {Total_spacecraft_mass} kg')
