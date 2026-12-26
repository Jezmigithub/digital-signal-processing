
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import butter, filtfilt
import os

os.makedirs("results", exist_ok=True)

# --------------------------------
# 1. SIGNAL GENERATION
# --------------------------------

fs = 500
duration = 2

N = int(fs * duration)

t = np.arange(N) / fs

# Useful 5 Hz signal
clean_signal = np.sin(2 * np.pi * 5 * t)

# --------------------------------
# 2. NOISE ADDITION
# --------------------------------

# High-frequency noise
noise = 0.5 * np.sin(2 * np.pi * 80 * t)

# Add noise
noisy_signal = clean_signal + noise

# --------------------------------
# 3. FFT ANALYSIS
# --------------------------------

fft_result = np.fft.rfft(noisy_signal)

frequencies = np.fft.rfftfreq(N, 1/fs)

amplitude = 2 * np.abs(fft_result) / N
amplitude[0] = amplitude[0] / 2

# --------------------------------
# 4. DIGITAL FILTERING
# --------------------------------

cutoff = 10
order = 4

b, a = butter(order, cutoff, btype='low', fs=fs)

filtered_signal = filtfilt(b, a, noisy_signal)

# --------------------------------
# 5. FILTERED SIGNAL FFT
# --------------------------------

filtered_fft = np.fft.rfft(filtered_signal)

filtered_amplitude = 2 * np.abs(filtered_fft) / N
filtered_amplitude[0] = filtered_amplitude[0] / 2

# --------------------------------
# 6. PERFORMANCE MEASUREMENT
# --------------------------------

error = clean_signal - filtered_signal

mse = np.mean(error**2)

print("SIGNAL ANALYSIS RESULTS")
print("-----------------------")
print("Sampling Frequency:", fs, "Hz")
print("Number of Samples:", N)
print("Signal Frequency: 5 Hz")
print("Noise Frequency: 80 Hz")
print("Filter Cutoff:", cutoff, "Hz")
print("Mean Squared Error:", mse)

# --------------------------------
# 7. PLOTTING
# --------------------------------

plt.figure(figsize=(12, 10))

plt.subplot(4, 1, 1)
plt.plot(t, clean_signal)
plt.title("Original Clean Signal")
plt.ylabel("Amplitude")
plt.grid()

plt.subplot(4, 1, 2)
plt.plot(t, noisy_signal)
plt.title("Noisy Signal")
plt.ylabel("Amplitude")
plt.grid()

plt.subplot(4, 1, 3)
plt.plot(t, filtered_signal)
plt.title("Filtered Signal")
plt.ylabel("Amplitude")
plt.grid()

plt.subplot(4, 1, 4)
plt.plot(frequencies, amplitude, label="Before Filtering")
plt.plot(frequencies, filtered_amplitude,
         label="After Filtering")
plt.title("Frequency Spectrum Comparison")
plt.xlabel("Frequency (Hz)")
plt.ylabel("Amplitude")
plt.xlim(0, 100)
plt.legend()
plt.grid()

plt.tight_layout()

plt.savefig("results/complete_signal_analysis.png")
plt.show()
