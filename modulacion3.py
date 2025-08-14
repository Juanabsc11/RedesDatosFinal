import numpy as np # type: ignore
import matplotlib.pyplot as plt # type: ignore

# Parámetros
fm = 5      # Frecuencia del mensaje (Hz)
fc = 50     # Frecuencia de la portadora (Hz)
fs = 1000   # Frecuencia de muestreo (Hz)
duracion = 1  # en segundos

# Vector de tiempo
t = np.arange(0, duracion, 1/fs)

# Portadora
c_t = np.sin(2 * np.pi * fc * t)

# Mensaje con sobremodulación (amplitud > 1)
m_t = 1.5 * np.sin(2 * np.pi * fm * t)  # Amplitud = 1.5

# Señal AM sobremodulada
AM = (1 + m_t) * c_t

# Gráficos
plt.figure(figsize=(12, 9))

plt.subplot(3, 1, 1)
plt.plot(t, m_t, 'b')
plt.title('Mensaje con Sobremodulación (Amplitud=1.5)')
plt.xlabel('Tiempo (s)')
plt.ylabel('Amplitud')

plt.subplot(3, 1, 2)
plt.plot(t, c_t, 'r')
plt.title('Portadora (50 Hz)')
plt.xlabel('Tiempo (s)')
plt.ylabel('Amplitud')

plt.subplot(3, 1, 3)
plt.plot(t, AM, 'g')
plt.title('AM con Distorsión (Sobremodulación)')
plt.xlabel('Tiempo (s)')
plt.ylabel('Amplitud')

plt.tight_layout()
plt.show()
