import numpy as np

# Constants
B = 0.00009031  # Shifting constant
E_min, E_max = 2.0, 4.5  # Energy range in eV
num_points = 2001  # Number of points in the energy grid
output_combined_file = "J_all_combined.dat"  # Combined output file

# Provided filenames for energy and probabilities
provided_J_values = [0, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 110, 120]
J_files = {J: f"v00j00J{J:03}.dat" for J in provided_J_values}

# Load probabilities from a file
def load_data(file):
    """Load energy and probability data from a file."""
    data = np.loadtxt(file)
    return data[:, 0], data[:, 1]  # Assuming columns: Energy, Probability

# Interpolate probabilities to a common energy grid
E_common = np.linspace(E_min, E_max, num_points)
provided_probabilities = {}

for J, file in J_files.items():
    E, P = load_data(file)
    provided_probabilities[J] = np.interp(E_common, E, P)

# Function to calculate J-shifted probabilities
def J_shift_probability(E, P_base, B, J_target, J_base):
    """Shift probabilities for a given target J using the J-shifting formula."""
    shift = B * (J_target - J_base) * (J_target + J_base + 1)
    return np.interp(E, E + shift, P_base, left=0, right=0)

# Calculate intermediate J probabilities and save outputs
all_probabilities = {}
intermediate_files = []

for i in range(len(provided_J_values) - 1):
    J_start = provided_J_values[i]
    J_end = provided_J_values[i + 1]
    P_start = provided_probabilities[J_start]
    
    # Compute intermediate J probabilities
    intermediate_J = range(J_start + 1, J_end)
    intermediate_output_file = f"J{J_start:03}_to_J{J_end:03}.dat"
    intermediate_files.append(intermediate_output_file)
    
    with open(intermediate_output_file, "w") as f:
        for J in intermediate_J:
            shifted_probs = J_shift_probability(E_common, P_start, B, J, J_start)
            all_probabilities[J] = shifted_probs  # Store for combined output
            
            # Write individual file for intermediate J values
            for E, P in zip(E_common, shifted_probs):
                f.write(f"{E:.6f}\t{P:.6e}\n")
    
    print(f"Intermediate J probabilities saved to {intermediate_output_file}")

# Combine all probabilities (including provided and intermediate) into one file
with open(output_combined_file, "w") as f:
    for J in sorted(all_probabilities.keys() | provided_probabilities.keys()):
        if J in provided_probabilities:
            probs = provided_probabilities[J]
        else:
            probs = all_probabilities[J]
        
        for E, P in zip(E_common, probs):
            f.write(f"{E:.6f}\t{P:.6e}\n")

print(f"Combined probabilities for all J saved to {output_combined_file}")

