
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import butter, filtfilt
import os

os.makedirs("results", exist_ok=True)

# Sampling parameters
fs = 500
duration = 2

t = np.arange(0, duration, 1/fs)

# Generate useful signal (5 Hz)
clean_signal = np.sin(2 * np.pi * 5 * t)

# Generate high-frequency noise (80 Hz)
noise = 0.5 * np.sin(2 * np.pi * 80 * t)

# Combine signal and noise
noisy_signal = clean_signal + noise

# Design low-pass Butterworth filter
cutoff = 10
order = 4

b, a = butter(order, cutoff, btype='low', fs=fs)

# Apply filter
filtered_signal = filtfilt(b, a, noisy_signal)

# Plot signals
plt.figure(figsize=(10, 8))

plt.subplot(3, 1, 1)
plt.plot(t, clean_signal)
plt.title("Original Clean Signal (5 Hz)")
plt.grid()

plt.subplot(3, 1, 2)
plt.plot(t, noisy_signal)
plt.title("Noisy Signal (5 Hz + 80 Hz)")
plt.grid()

plt.subplot(3, 1, 3)
plt.plot(t, filtered_signal)
plt.title("Filtered Signal (Low-Pass Filter)")
plt.xlabel("Time (seconds)")
plt.grid()

plt.tight_layout()

plt.savefig("results/filtering_comparison.png")
plt.show()
