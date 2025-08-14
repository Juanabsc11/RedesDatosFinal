import numpy as np # type: ignore
import matplotlib.pyplot as plt # type: ignore

# Parámetros
fs = 1000          # Frecuencia de muestreo
fc = 50            # Frecuencia de la portadora
duracion = 1       # segundos
t = np.arange(0, duracion, 1/fs)

# Mensaje digital binario (0 y 1)
m_t = np.array([0,1,0,1,1,0,1,0])
# Expandiendo para que coincida con tiempo
m_t_cont = np.repeat(m_t, len(t)//len(m_t))

# Portadora
c_t = np.sin(2 * np.pi * fc * t)

# Modulación ASK: amplitud 0 o 1
ASK = (1 + m_t_cont) * c_t

# Gráficos
plt.figure(figsize=(12, 9))
plt.subplot(3,1,1)
plt.plot(t, m_t_cont, 'b')
plt.title('Mensaje Binario (0 y 1)')

plt.subplot(3,1,2)
plt.plot(t, c_t, 'r')
plt.title('Portadora (50 Hz)')

plt.subplot(3,1,3)
plt.plot(t, ASK, 'g')
plt.title('Señal ASK')
plt.tight_layout()
plt.show()
