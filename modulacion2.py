import numpy as np # type: ignore
import matplotlib.pyplot as plt # type: ignore

# Parámetros
fc = 50     # Frecuencia de la portadora (Hz)
fs = 1000   # Frecuencia de muestreo (Hz)
duracion = 1  # en segundos

# Vector de tiempo
t = np.arange(0, duracion, 1/fs)

# Portadora senoidal
c_t = np.sin(2 * np.pi * fc * t)

# Señal de mensaje cuadrática
m_t = 0.5 * (t**2 - 0.5)  # Forma cuadrática centrada

# Señal AM
AM = (1 + m_t) * c_t  

# Gráficos
plt.figure(figsize=(12, 9))

plt.subplot(3, 1, 1)  
plt.plot(t, m_t, 'b')  
plt.title('Señal de Mensaje (Cuadrática)')  
plt.xlabel('Tiempo (s)')
plt.ylabel('Amplitud')

plt.subplot(3, 1, 2)  
plt.plot(t, c_t, 'r')  
plt.title('Portadora (50 Hz)')  
plt.xlabel('Tiempo (s)')
plt.ylabel('Amplitud')

plt.subplot(3, 1, 3)  
plt.plot(t, AM, 'g')  
plt.title('AM con Mensaje No Lineal')  
plt.xlabel('Tiempo (s)')
plt.ylabel('Amplitud')

plt.tight_layout()
plt.show()
