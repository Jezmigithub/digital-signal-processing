
import numpy as np
import matplotlib.pyplot as plt
import os

os.makedirs("results", exist_ok=True)

# Sampling parameters
fs = 1000
duration = 1

# Number of samples
N = int(fs * duration)

# Time axis
t = np.arange(N) / fs

# Generate two sine waves
signal1 = np.sin(2 * np.pi * 5 * t)
signal2 = 0.5 * np.sin(2 * np.pi * 20 * t)

# Combine both signals
combined_signal = signal1 + signal2

# Perform FFT
fft_result = np.fft.rfft(combined_signal)

# Calculate corresponding frequencies
frequencies = np.fft.rfftfreq(N, 1/fs)

# Calculate amplitude spectrum
amplitude = (2/N) * np.abs(fft_result)

# Correct DC component
amplitude[0] = amplitude[0] / 2

# Plot time-domain signal
plt.figure(figsize=(10, 7))

plt.subplot(2, 1, 1)
plt.plot(t, combined_signal)
plt.xlim(0, 0.5)
plt.title("Combined Signal - Time Domain")
plt.xlabel("Time (seconds)")
plt.ylabel("Amplitude")
plt.grid()

# Plot frequency-domain signal
plt.subplot(2, 1, 2)
plt.plot(frequencies, amplitude)
plt.title("FFT - Frequency Domain")
plt.xlabel("Frequency (Hz)")
plt.ylabel("Amplitude")
plt.xlim(0, 50)
plt.grid()

plt.tight_layout()

plt.savefig("results/fft_analysis.png")
plt.show()

# Identify the strongest frequency components
peak_indices = np.argsort(amplitude[1:])[-2:] + 1
peak_indices = peak_indices[np.argsort(amplitude[peak_indices])[::-1]]

print("Detected frequency components:")

for index in peak_indices:
    print(f"{frequencies[index]:.1f} Hz, amplitude = {amplitude[index]:.2f}")
