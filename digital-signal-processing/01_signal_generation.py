
import numpy as np
import matplotlib.pyplot as plt
import os

os.makedirs("results", exist_ok=True)

# Original signal
f = 5
duration = 1

# High-resolution time axis
t = np.linspace(0, duration, 5000, endpoint=False)

# Continuous-like sine signal
signal = np.sin(2 * np.pi * f * t)

# Sampling frequency
fs = 20

# Sampling time points
ts = np.arange(0, duration, 1/fs)

# Sampled signal
sampled = np.sin(2 * np.pi * f * ts)

# Quantization: 3-bit, 8 levels
bits = 3
levels = 2**bits

minimum = -1
maximum = 1

step_size = (maximum - minimum) / levels

quantized = np.round(
    (sampled - minimum) / step_size
) * step_size + minimum

quantized = np.clip(
    quantized,
    minimum + step_size/2,
    maximum - step_size/2
)

# Plot
plt.figure(figsize=(10, 7))

plt.subplot(3, 1, 1)
plt.plot(t, signal)
plt.title("Original Signal")
plt.grid()

plt.subplot(3, 1, 2)
plt.plot(t, signal, alpha=0.5)
plt.stem(ts, sampled)
plt.title("Sampled Signal")
plt.grid()

plt.subplot(3, 1, 3)
plt.step(ts, quantized, where="mid")
plt.title("Quantized Signal (3-bit)")
plt.xlabel("Time (seconds)")
plt.grid()

plt.tight_layout()
plt.savefig("results/sampling_quantization.png")
plt.show()
