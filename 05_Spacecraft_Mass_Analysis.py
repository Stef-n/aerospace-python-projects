# Exercise 5 - Spacecraft Mass Analysis
# Define masses
structure_mass = float(input("Enter structure mass:"))
payload_mass = float(input("Enter payload mass:"))
eps_mass = float(input("Enter mass of Electrical Power Subsystem:"))
adcs_mass = float(input("Enter mass of ADCS:"))
communication_mass = float(input("Enter communication mass:"))
masses = [structure_mass, payload_mass, eps_mass, adcs_mass, communication_mass]

# Define the function calculate_total_mass
def calculate_total_mass(masses):
    total_spacecraft_mass = sum(masses)
    return total_spacecraft_mass

total_mass = calculate_total_mass(masses)
print("Total Spacecraft Mass:", total_mass, "kg")

def check_mass_limit(total_mass, mass_limit):
    if(total_mass<=mass_limit):
            print("Maximum allowable mass: 12.0 kg")
            print("Mass constraint: PASSED")
    else:
         print("Maximum allowable mass: 12.0 kg")
         print("Mass constraint: FAILED")
   
    

check_mass_limit(total_mass,12)
