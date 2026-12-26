
import numpy as np
import matplotlib.pyplot as plt
import os

os.makedirs("results", exist_ok=True)

# Signal parameters
A = 5
f = 5
fs = 1000
duration = 1

# Time axis
t = np.arange(0, duration, 1/fs)

# Generate clean sine wave
clean_signal = A * np.sin(2 * np.pi * f * t)

# Generate Gaussian noise
noise = np.random.normal(0, 5, len(t))

# Add noise to original signal
noisy_signal = clean_signal + noise

# Calculate signal and noise power
signal_power = np.mean(clean_signal**2)
noise_power = np.mean(noise**2)

# Calculate SNR
snr = 10 * np.log10(signal_power / noise_power)

print("Signal Power:", signal_power)
print("Noise Power:", noise_power)
print("SNR:", snr, "dB")

# Plot signals
plt.figure(figsize=(10, 7))

plt.subplot(3, 1, 1)
plt.plot(t, clean_signal)
plt.title("Clean Signal")
plt.grid()

plt.subplot(3, 1, 2)
plt.plot(t, noise)
plt.title("Gaussian Noise")
plt.grid()

plt.subplot(3, 1, 3)
plt.plot(t, noisy_signal)
plt.title("Noisy Signal")
plt.xlabel("Time (seconds)")
plt.grid()

plt.tight_layout()
plt.savefig("results/noise_comparison.png")
plt.show()
