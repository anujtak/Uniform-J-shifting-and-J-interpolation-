import numpy as np
import os

# Constants
k_B = 8.617333262145e-5  # Boltzmann constant in eV/K
T = 10000  # Temperature in Kelvin
energy_start = 2.0  # Start of energy range in eV
energy_end = 4.5  # End of energy range in eV
grid_points =2001  # Number of energy grid points
delta_E = (energy_end - energy_start) / (grid_points - 1)  # Energy step
energies = np.linspace(energy_start, energy_end, grid_points)  # Energy grid

# J values to calculate B(T)
J_values = np.arange(0, 130, 10)

# Function to calculate Q_J (partition function)
def calculate_partition_function(probabilities):
    print("probabilities:", probabilities.shape)
    print("energies:", energies.shape) 

    return np.sum(probabilities * np.exp(-energies / (k_B * T)) * delta_E)

# Calculate B(T) for each J
output_data = []
for J in J_values:
   # file_name = f"J{str(J).zfill(3)}j00k00n2tot.dat"
    file_name = f"v00j00J{str(J).zfill(3)}.dat"
    # Check if the file exists
    if not os.path.exists(file_name):
        print(f"File {file_name} not found. Skipping...")
        continue
    
    # Load probability data
    data = np.loadtxt(file_name)  # Assuming file format is (energy, probability)
    probabilities = data[:, 1]  # Second column: probabilities
    
    # Calculate partition functions
    Q_0 = calculate_partition_function(probabilities) if J == 0 else Q_0  # Keep Q_0 constant for other J
    Q_J = calculate_partition_function(probabilities)
    
    # Calculate B(T)
    if J > 0:
        B_T = (k_B * T) / (J * (J + 1)) * np.log(Q_0 / Q_J)
        output_data.append((J, B_T))

# Write results to output file
output_file = "shifting_constants.txt"
with open(output_file, "w") as f:
    f.write("J\tB(T) [eV]\n")
    for J, B_T in output_data:
        f.write(f"{J}\t{B_T:.8f}\n")

print(f"Shifting constants saved to {output_file}")

