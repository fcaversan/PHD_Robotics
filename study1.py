import control as ct
import matplotlib.pyplot as plt
import numpy as np

# 1. Define the System Numerator and Denominator coefficients from Page 48
num = [100]  # [cite: 421]
den = [1, 10, 100]  # s^2 + 10s + 100 [cite: 422]

# 2. Create the Continuous-Time Transfer Function
G = ct.tf(num, den)  # [cite: 423]

print(f"System Transfer Function:\n{G}")

# 3. Compute Stability Margins: Gain Margin, Phase Margin, and their crossover frequencies
gm, pm, wg, wp = ct.margin(G)

print("\n--- STABILITY ANALYSIS ---")
print(f"Gain Margin (dB): {20 * np.log10(gm) if gm != float('inf') else 'Infinity'}")
print(f"Phase Margin (degrees): {pm:.2f}° (Desired: >= 45°)")
print(f"Gain Crossover Freq (rad/s): {wg:.2f}")
print(f"Phase Crossover Freq (rad/s): {wp:.2f}")

# 4. Generate the Bode Plot explicitly
plt.figure(figsize=(10, 6))
ct.bode_plot(G, dB=True, Hz=False, grid=True)
plt.suptitle("Bode Plot of Second-Order System (Page 48 Example)")
plt.show()
