import numpy as np # type: ignore
import matplotlib.pyplot as plt # type: ignore


# Parámetros
fs = 1000
duracion = 1
t = np.arange(0, duracion, 1/fs)

# Mensaje digital binario
m_t = np.array([0,1,0,1,1,0,1,0])
m_t_cont = np.repeat(m_t, len(t)//len(m_t))

# Frecuencias para 0 y 1
f0 = 30
f1 = 70

# Señal FSK
FSK = np.where(m_t_cont==0, np.sin(2*np.pi*f0*t), np.sin(2*np.pi*f1*t))

# Gráficos
plt.figure(figsize=(12,9))
plt.subplot(3,1,1)
plt.plot(t, m_t_cont, 'b')
plt.title('Mensaje Binario (0 y 1)')
plt.xlabel('Tiempo (s)')
plt.ylabel('Amplitud')

plt.subplot(3,1,2)
plt.plot(t, np.zeros_like(t), 'r')
plt.title('Portadora: frecuencia cambia según bit')
plt.xlabel('Tiempo (s)')
plt.ylabel('Referencia')

plt.subplot(3,1,3)
plt.plot(t, FSK, 'g')
plt.title('Señal FSK')
plt.xlabel('Tiempo (s)')
plt.ylabel('Amplitud')

plt.tight_layout()
plt.show()
