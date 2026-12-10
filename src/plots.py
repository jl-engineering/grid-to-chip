import numpy as np
import matplotlib.pyplot as plt
from stages import transformer_efficiency

s_rated = 2000 #kVA
pf = 0.95 
p_core = 3.05 #kW
p_sc = 14.45 #kW

x = np.linspace(0.05, 1, 300)
eta = transformer_efficiency(x, s_rated, pf, p_core, p_sc)

plt.plot(x, eta * 100)
plt.xlabel("Load fraction x")
plt.ylabel("Efficiency %")
plt.title("2000 kVA transformer efficiency vs load fraction")
plt.grid(True)
x_peak = np.sqrt(p_core / p_sc)
plt.axvline(x_peak, linestyle="dashed", color="grey", label = f"Peak at x = {x_peak:.2f}")
plt.legend()

plt.savefig('figures/transformer_efficiency.png', dpi=200)
plt.show()