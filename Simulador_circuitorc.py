import numpy as np
import matplotlib.pyplot as plt

t = np.linspace(0, 1.5, 1000)

# Carga q(t) = 10 * t * e^(-5t)
q_t = 10 * t * np.exp(-5 * t)

# Voltaje de entrada E(t) = 100 * e^(-5t)
E_t = 100 * np.exp(-5 * t)

# Creamos una figura con 2 filas y 1 columna
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 12))
plt.subplots_adjust(hspace=0.3) 

# =============================================================================
# GRÁFICA SUPERIOR: 
# =============================================================================
ax1.plot(t, q_t, label=r'Carga $q(t) = 10te^{-5t}$', color='blue', linewidth=2)
ax1.set_title('Gráfica 1: Análisis de la Carga', fontsize=14)
ax1.set_xlabel('Tiempo (s)', fontsize=12)
ax1.set_ylabel('Carga (Coulombs)', fontsize=12)
ax1.axhline(0, color='black', linewidth=0.8, linestyle='--')
ax1.grid(True, linestyle=':', alpha=0.7)
ax1.legend(fontsize=12, loc='upper right')

# Cálculo y anotación del máximo 
t_max = 0.2
q_max = 10 * t_max * np.exp(-5 * t_max)
ax1.plot(t_max, q_max, 'ro') 
ax1.annotate(f'Máx carga\n({t_max}s, {q_max:.3f}C)', 
             xy=(t_max, q_max), xytext=(t_max+0.1, q_max),
             arrowprops=dict(facecolor='black', shrink=0.05))

# =============================================================================
# GRÁFICA INFERIOR: Comparación Carga variable
# =============================================================================
color_q = 'tab:blue'
ax2.set_title('Gráfica 2: Comparación Carga Variable', fontsize=14)
ax2.set_xlabel('Tiempo (s)')
ax2.set_ylabel('Carga q(t) [Coulombs]', color=color_q)
ax2.plot(t, q_t, color=color_q, linewidth=2, label='Carga q(t)')
ax2.tick_params(axis='y', labelcolor=color_q)
ax2.grid(True, alpha=0.3)
ax3 = ax2.twinx()  
color_e = 'tab:red'
ax3.set_ylabel('Voltaje Fuente E(t) [Volts]', color=color_e)  
ax3.plot(t, E_t, color=color_e, linestyle='--', linewidth=2, label='Voltaje Fuente E(t)')
ax3.tick_params(axis='y', labelcolor=color_e)


plt.show()