import numpy as np
import os

# --- Constants ---
k_B = 8.617333262145e-5  # Boltzmann constant in eV/K
T = 10000                # Temperature in Kelvin
energy_start = 2.0       # Start of energy range in eV
energy_end = 4.5         # End of energy range in eV
grid_points = 2001       # Number of energy grid points
delta_E = (energy_end - energy_start) / (grid_points - 1)  # Energy step
energies = np.linspace(energy_start, energy_end, grid_points)  # Energy grid

# --- J values for which to calculate B(T) ---
J_values = np.arange(0, 130, 10)


# --- Function to calculate Q_J (partition function) ---
def calculate_partition_function(probabilities, energies, delta_E):
    # Align shapes if mismatch
    n = min(len(probabilities), len(energies))
    if len(probabilities) != len(energies):
        print(f"⚠️  Mismatch: probabilities({len(probabilities)}), energies({len(energies)}). Truncating to {n}.")
    probabilities = probabilities[:n]
    energies = energies[:n]

    # Compute partition function
    return np.sum(probabilities * np.exp(-energies / (k_B * T)) * delta_E)


# --- Main Calculation ---
output_data = []
Q_0 = None  # Initialize reference partition function

for J in J_values:
    file_name = f"v00j00J{str(J).zfill(3)}.dat"

    if not os.path.exists(file_name):
        print(f"File {file_name} not found. Skipping...")
        continue

    # Load data
    try:
        data = np.loadtxt(file_name)  # Expected format: (energy, probability)
    except Exception as e:
        print(f"❌ Error reading {file_name}: {e}")
        continue

    # Validate file format
    if data.ndim != 2 or data.shape[1] < 2:
        print(f"❌ Invalid data format in {file_name}, expected at least 2 columns.")
        continue

    # Extract probabilities
    probabilities = data[:, 1]

    # Compute partition function
    Q_J = calculate_partition_function(probabilities, energies, delta_E)

    # Store Q_0 for J=0
    if J == 0:
        Q_0 = Q_J
      #  B_T = 0.0
      #  output_data.append((J, B_T))
        continue

    # Compute B(T) for other J
    #if Q_0 is not None and Q_J > 0:
    #    B_T = (k_B * T) / (J * (J + 1)) * np.log(Q_0 / Q_J)
    #    output_data.append((J, B_T))

    # Compute B(T)
    if Q_0 is not None and Q_J > 0:
        B_T = (k_B * T) / (J * (J + 1)) * np.log(Q_0 / Q_J)
        output_data.append((J, B_T))
    else:
        print(f"⚠️  Skipping J={J} due to invalid Q values.")

# --- Write Output ---
output_file = "shifting_constants.txt"
with open(output_file, "w") as f:
    f.write("J\tB(T) [eV]\n")
    for J, B_T in output_data:
        f.write(f"{J}\t{B_T:.8e}\n")

print(f"✅ Shifting constants saved to {output_file}")

