import numpy as np
import requests
import base64

import librosa
import matplotlib.pyplot as plt
import scipy

# Read the WAV file
y, sr = librosa.load('hush/test_noise.wav')

with open('hush/test_noise.wav', 'rb') as f:
    input_data = f.read()
    input_data = base64.b64encode(input_data)


def query(input_data):
    response = requests.post('http://hush.advml.com/score', json={'data': input_data})
    return response.json()

def melspectrogram(y, sr, n_fft=2048, hop_length=512, n_mels=128):
  """
  Compute the mel-spectrogram of a WAV file.

  Args:
    y: A NumPy array containing the audio data.
    sr: The sampling rate of the audio file.
    n_fft: The window size used for the STFT.
    hop_length: The hop size used for the STFT.
    n_mels: The number of mel frequency bands.

  Returns:
    A NumPy array containing the mel-spectrogram.
  """

  # Compute the STFT.
  stft = librosa.core.stft(y, n_fft=n_fft, hop_length=hop_length)

  # Compute the magnitude spectrogram.
  mag_spectrogram = np.abs(stft)

  # Compute the mel filterbank.
  mel_filterbank = librosa.filters.mel(sr=sr, n_fft=n_fft, n_mels=n_mels)

  mel_filterbank = mel_filterbank.T
  mag_spectrogram = mag_spectrogram.T

  # Compute the mel-spectrogram.
  mel_spectrogram = np.dot(mag_spectrogram, mel_filterbank)

  return mel_spectrogram

print(query(input_data.decode()))

waveform = y.real
psd = librosa.core.stft(y)
mel_spectrogram = melspectrogram(y, sr)


# Plot the waveform
plt.plot(waveform)
plt.xlabel("Time (seconds)")
plt.ylabel("Amplitude")
plt.title("Waveform")
#plt.show()

# Plot the PSD
plt.plot(psd)
plt.xlabel("Frequency (Hz)")
plt.ylabel("Power (dB)")
plt.title("Power Spectral Density")
#plt.show()

# Plot the mel-spectrogram
plt.imshow(mel_spectrogram, aspect="auto", origin="lower")
plt.xlabel("Time (seconds)")
plt.ylabel("Frequency (Hz)")
plt.title("Mel-Spectrogram")
#plt.show()
