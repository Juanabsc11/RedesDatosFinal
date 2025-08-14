import numpy as np # type: ignore
import matplotlib.pyplot as plt # type: ignore

# Parámetros
fs = 1000   # Frecuencia de muestreo (Hz)
duracion = 1  # segundos
t = np.arange(0, duracion, 1/fs)

fc = 50  # Frecuencia de la portadora (Hz)

# Mensaje simulando audio (frecuencias múltiples)
m_t = 0.7 * np.sin(2 * np.pi * 5 * t) + 0.3 * np.sin(2 * np.pi * 15 * t)

# Portadora senoidal
c_t = np.sin(2 * np.pi * fc * t)

# Modulación AM
AM = (1 + m_t) * c_t

# Gráficos
plt.figure(figsize=(12, 9))

plt.subplot(3, 1, 1)
plt.plot(t, m_t, 'b')
plt.title('Mensaje Complejo (5 Hz + 15 Hz)')
plt.xlabel('Tiempo (s)')
plt.ylabel('Amplitud')

plt.subplot(3, 1, 2)
plt.plot(t, c_t, 'r')
plt.title('Portadora (50 Hz)')
plt.xlabel('Tiempo (s)')
plt.ylabel('Amplitud')

plt.subplot(3, 1, 3)
plt.plot(t, AM, 'g')
plt.title('AM con Mensaje de Banda Ancha')
plt.xlabel('Tiempo (s)')
plt.ylabel('Amplitud')

plt.tight_layout()
plt.show()
