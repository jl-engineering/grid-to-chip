# Three-phase power basics

## Why it matters
Cable loss is I²R, so the current needed to deliver a given power decides
how much power the cables waste. This note works out that current at three
supply voltages.

## Key equations

**Line vs phase voltage:** $V_{LL} = \sqrt{3}\,V_{ph}$
(400 V = √3 × 230 V).
Why: line voltage is the difference between two phases 120° apart.
With $V_a = V\angle 0^\circ$ and $V_b = V\angle -120^\circ$:

$$V_a - V_b = V\left(\tfrac{3}{2} + j\tfrac{\sqrt{3}}{2}\right), \quad |V_a - V_b| = \sqrt{3}\,V$$

So line voltage is √3 × phase voltage, leading by 30°.
([phasor sketch](../figures/line-vs-phase-phasor.jpg))

**Three-phase power:** $P = \sqrt{3}\,V_{LL}\,I\cos\varphi$
Where it comes from: one phase gives $V_{ph} I\cos\varphi$, so three give
$3V_{ph} I\cos\varphi$. Sub in $V_{ph} = V_{LL}/\sqrt{3}$ and you get
$\sqrt{3}\,V_{LL}\,I\cos\varphi$. φ is the angle between phase voltage and
phase current. The power factor *is* cos φ, so plug in 0.95 directly,
not cos(0.95).

**Power factor:** cos φ is the share of current that does useful work.
For the same power, $I \propto 1/\cos\varphi$, so loss $\propto 1/\cos^2\varphi$.
At PF 0.95 that's 5.3% more current and ~11% more loss than at PF 1.

## Self-test: current to deliver 1 MW

| Supply | Formula | Current |
|---|---|---|
| 400 V AC, 3-phase, PF 0.95 | $10^6 / (\sqrt{3}\cdot400\cdot0.95)$ | 1.52 kA |
| 800 V DC | $10^6 / 800$ | 1.25 kA |
| 54 V DC | $10^6 / 54$ | 18.5 kA |

## Takeaway
Lower voltage means more current for the same power, and loss grows with
current squared. 54 V needs ~14.8× the current of 800 V, so ~220× the I²R
loss in the same conductor. 400 V three-phase AC and 800 V DC need similar
currents.

## Next up
- Work through MIT OCW 6.061 Ch. 3 (Polyphase Networks) to deepen the theory behind three-phase systems.
- Read about how power is delivered in data centres, and which voltages are used at each stage (i.e.NVIDIA's blog on its new rack power architecture).
- Prove on paper that balanced three-phase power is contant. 


## Sources
- Kuphaldt, T. R., "Three-phase Power Systems", *Lessons in Electric
  Circuits Vol. II*, All About Circuits,
  https://www.allaboutcircuits.com/textbook/alternating-current/chpt-10/three-phase-power-systems/
  (accessed 3 Dec 2026)
- Kuphaldt, T. R., "True, Reactive, and Apparent Power", All About Circuits,
  https://www.allaboutcircuits.com/textbook/alternating-current/chpt-11/true-reactive-and-apparent-power/
  (accessed 3 Dec 2026)