# Digital Signal Processing and Signal Analysis using Python

## Project Overview
This project demonstrates fundamental Digital Signal Processing (DSP) concepts using Python. It explores how signals are generated, sampled, affected by noise, analysed in the frequency domain, and improved using digital filters.
The project uses NumPy, Matplotlib, and SciPy to implement and visualise different signal-processing techniques.

## Objectives

- Generate and visualise different types of signals.
- Understand how sampling and quantization work.
- Study the effect of noise on signals.
- Analyse frequency components using Fast Fourier Transform (FFT).
- Design and implement digital filters.
- Compare signals before and after filtering.

## Experiments

| No. | Experiment | Description |
| 01 | Signal Generation | Generated sine, square, and triangular waves. |
| 02 | Sampling and Quantization | Studied how continuous signals are converted into discrete samples and quantized values. |
| 03 | Noise Generation | Added noise to a signal and observed how it affects the waveform. |
| 04 | FFT Analysis | Used FFT to identify the frequency components present in a combined signal. |
| 05 | Digital Filtering | Implemented a Butterworth low-pass filter to reduce high-frequency noise. |
| 06 | Complete Signal Analysis | Combined the different DSP techniques into one signal-processing workflow. |

## Tools and Libraries

- **Python** – Programming language.
- **NumPy** – Signal generation and numerical calculations.
- **Matplotlib** – Plotting and visualising signals.
- **SciPy** – Digital filter design and signal processing.

## Signal Processing Workflow

1. Generated a 5 Hz sine wave as the useful signal.
2. Added an 80 Hz sinusoidal component to simulate high-frequency noise.
3. Sampled the combined signal at 500 Hz.
4. Applied FFT to identify the frequency components.
5. Designed a fourth-order Butterworth low-pass filter with a 10 Hz cutoff frequency.
6. Used `filtfilt()` to filter the noisy signal.
7. Compared the original and filtered signals using Mean Squared Error (MSE).

The FFT comparison helped me observe how the unwanted high-frequency component was reduced after filtering.

## Installation

Clone the repository:

git clone https://github.com/YOUR_USERNAME/digital-signal-processing.git

Navigate to the project directory:

cd digital-signal-processing

Install the required libraries:

python -m pip install -r requirements.txt

Running the Project

Run any experiment individually:

python 01_signal_generation.py

For the complete signal analysis:

python 06_complete_analysis.py

The generated plots are saved in the results/ directory.

## Concepts Explored

- Signal amplitude, frequency, and time period.
- Sampling frequency and Nyquist theorem.
- Quantization and resolution.
- Gaussian and periodic noise.
- Signal-to-Noise Ratio (SNR).
- Fourier Transform and frequency spectrum.
- Low-pass digital filters.
- Butterworth filter design.
- Mean Squared Error (MSE).

## Applications

- Sensor signal processing.
- Biomedical signal analysis.
- Audio processing.
- Communication systems.
- Embedded systems.
- Digital instrumentation.

## Limitations

The experiments in this project use mathematically generated signals rather than signals collected from physical sensors.

The same techniques can be extended to real-world sensor measurements and hardware-based signal processing.

## Future Scope

- Acquiring real signals from sensors using a microcontroller.
- Using a Digilent Analog Discovery device to capture and analyse hardware signals.
- Exploring high-pass and band-pass filters.
- Implementing signal processing on embedded hardware.

