import numpy as np # type: ignore
import matplotlib.pyplot as plt # type: ignore

# Parámetros
fs = 1000
duracion = 1
t = np.arange(0, duracion, 1/fs)

# Mensaje binario
m_t = np.array([0, 1, 0, 1, 1, 0, 1, 0])

# Expandir mensaje para que coincida con el vector de tiempo
factor = len(t)//len(m_t)
m_t_cont = np.repeat(m_t, factor)

# Asegurar que tengan la misma longitud
m_t_cont = m_t_cont[:len(t)]

# Portadora
fc = 50

# Señal PSK: fase 0 para 0, fase pi para 1
PSK = np.sin(2 * np.pi * fc * t + m_t_cont.astype(float) * np.pi)

# Gráficos
plt.figure(figsize=(12, 9))

plt.subplot(3,1,1)
plt.plot(t, m_t_cont, 'b')
plt.title('Mensaje Binario (0 y 1)')
plt.xlabel('Tiempo (s)')
plt.ylabel('Amplitud')

plt.subplot(3,1,2)
plt.plot(t, np.sin(2*np.pi*fc*t), 'r')
plt.title('Portadora (50 Hz)')
plt.xlabel('Tiempo (s)')
plt.ylabel('Amplitud')

plt.subplot(3,1,3)
plt.plot(t, PSK, 'g')
plt.title('Señal PSK')
plt.xlabel('Tiempo (s)')
plt.ylabel('Amplitud')

plt.tight_layout()
plt.show()
