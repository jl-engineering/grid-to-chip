# Power chains: current vs 800 VDC

![Current AC power chain](../figures/800VDC-power-chain-diagram.pngCurrentAC-power-chain.png)
![800 VDC power chain](../figures/800VDC-power-chain-diagram.png)

## NVIDIA article 1: 800 VDC architecture
- The traditional 54 V in-rack power distribution is designed for kW loads,
  not MW loads. It approaches its physical limits as racks pass 200 kW.
- The current 54 V system relies on bulky copper busbars:
  - **Space:** uses up to 64 U of rack space for Kyber at MW scale, leaving
    little room for compute.
  - **Material cost:** a 1 MW rack at 54 VDC needs ~200 kg of copper busbar.
    The rack busbars alone in a 1 GW data centre need up to 200,000 kg.
  - **Repeated AC/DC conversions** waste energy and add points of failure
    (more upkeep and maintenance).
- **800 VDC solution:**
  - A single AC/DC conversion at the start of the chain: industrial-grade
    rectifiers convert 13.8 kV AC grid power directly to 800 VDC at the
    data centre perimeter. Fewer conversions means less power wasted.
  - Fewer PSUs with fans in the chain: fewer components, less heat, better
    reliability and efficiency.
  - 800 V busways replace 415 VAC distribution.
  - Direct 800 V input to compute racks removes rack-level AC/DC conversion,
    freeing space for compute and improving cooling for high-density racks.
  - Scales from 200 kW to 1 MW racks on the same infrastructure.
- An 800 V sidecar powered 576 Rubin Ultra GPUs in a single Kyber rack.

## NVIDIA article 2: building the 800 VDC ecosystem
- Two-pronged solution: 800 VDC distribution plus integrated,
  multi-timescale energy storage.
- For years, each significant processor advance meant roughly a 20% rise in
  power consumption. That predictable trend no longer holds.
- Delivering a MW at low voltage is impractical: P = VI, so it needs a
  massive current, which causes large I²R losses in the cables.
- AI data centres run as a single synchronous system, so a rack's power draw
  can swing from 30% to 100% and back in milliseconds. Components must be
  sized for peak power, not average.
- **Advantages of 800 VDC:**
  - Raising voltage is the most effective way to deliver more power while
    minimising resistive losses.
  - Generating 800 VDC at the facility and delivering it directly to 800 VDC
    racks removes redundant AC/DC and DC/DC conversions.
  - Less copper and cost: a three-wire DC setup (POS, RTN, PE) instead of
    four wires for AC means fewer conductors and smaller connectors.
  - Simpler, more reliable architecture.
- Multi-timescale energy storage (short-duration capacitors plus
  long-duration batteries) decouples GPU load swings from the grid.
- The Kyber rack uses a 64:1 LLC converter to step 800 VDC directly down to
  12 VDC next to the GPU, more efficient than and 26% smaller in area than
  traditional multi-stage approaches.

## NVIDIA article 3: why scaling AI needs a new power architecture
- The bottleneck isn't just the wattage; it's getting power from the grid
  to the GPU.
- Traditional systems convert between AC and DC many times; 800 VDC
  simplifies this.
- Existing AC-based facilities can swap in the NVIDIA 800 VDC power rack
  with no changes to the building's electrical system.

## IEEE Spectrum: data centers are transitioning from AC to DC
- Recent advances in power electronics have increased interest in DC.
- **Traditional grid-to-chip chain:**
  1. Power enters as medium-voltage AC (1–35 kV).
  2. A transformer steps it down to low-voltage AC (480 or 415 V).
  3. A UPS converts it to DC for battery storage...
  4. ...then back to AC.
  5. The server power supply converts it to low-voltage DC (54 VDC) for the chips.
- Every conversion step loses power.
- Converting 13.8 kV AC directly to 800 VDC at the perimeter removes most
  conversion steps: fewer fans and PSUs, higher reliability, less heat,
  better efficiency and a smaller footprint.

## Schneider Electric WP157: UPS eco-mode
- A double-conversion UPS has a rectifier (AC → DC) and an inverter
  (DC → AC), with the battery on the DC link between them. A static bypass
  switch provides a direct path from input to output.
- **Online mode (normal):** the load always runs through the rectifier and
  inverter; the bypass is only used during a fault.
- **Eco-mode:** the load runs through the bypass (raw grid power) and the
  inverter only takes over when a problem is detected.
- Double-conversion efficiency is 94–97%; the bypass path is 98–99%.
- Few operators use eco-mode: switching to the inverter takes 1–16 ms,
  during which the load is exposed to the problem. There are also
  reliability risks (thermal shock, battery cycling, fault clearing).
  **So my base case is double conversion.**
- UPS losses also cost cooling energy: cooling energy = loss ÷ COP of the
  cooling plant (COP typically 2–6).
- The % saving in total facility energy is slightly *less* than the %
  UPS efficiency improvement. Overstating this is a common mistake.

## Claims to check
| Claim | Source |
|---|---|
| 800 VDC carries 85% more power through the same gauge conductor than 415 VAC, with 45% less copper | NVIDIA, "NVIDIA 800 VDC Architecture Will Power the Next Generation of
  AI Factories",|
| 800 VDC carries 157% more power through the same gauge copper than 415 VAC | NVIDIA article 2 |
| Up to 5% end-to-end efficiency improvement | NVIDIA, "NVIDIA 800 VDC Architecture Will Power the Next Generation of
  AI Factories", |
| Up to 70% reduction in maintenance costs | NVIDIA, "NVIDIA 800 VDC Architecture Will Power the Next Generation of
  AI Factories", |
| End-to-end efficiency of traditional systems can be below 90% | NVIDIA, "Building the 800 VDC Ecosystem for Efficient, Scalable AI
  Factories" |
| 64:1 LLC converter takes 26% less area than multi-stage approaches | NVIDIA, "Building the 800 VDC Ecosystem for Efficient, Scalable AI
  Factories"|

## Open questions
- What do POS, RTN and PE stand for exactly? (Not defined in NVIDIA article 2.)
- Why do NVIDIA articles 1 and 2 give different figures (85% vs 157%) for
  extra power through the same conductor?
- What replaces the UPS's backup role in the 800 VDC chain? (NVIDIA
  article 2 mentions energy storage on the DC side.)
- How does UPS efficiency vary with load? WP157 gives no curve, so I need
  a UPS datasheet.

## Sources
- NVIDIA, "NVIDIA 800 VDC Architecture Will Power the Next Generation of
  AI Factories", https://developer.nvidia.com/blog/nvidia-800-v-hvdc-architecture-will-power-the-next-generation-of-ai-factories/
  (accessed 7 Dec 2026)
- NVIDIA, "Building the 800 VDC Ecosystem for Efficient, Scalable AI
  Factories", https://developer.nvidia.com/blog/building-the-800-vdc-ecosystem-for-efficient-scalable-ai-factories/
  (accessed 7 Dec 2026)
- NVIDIA, "Why Scaling AI Compute Performance Requires a New Power
  Architecture", https://blogs.nvidia.com/blog/800-vdc-power-architecture-ai-factory/
  (accessed 7 Dec 2026)
- Robb, D., "Data Centers Are Transitioning From AC to DC", IEEE Spectrum,
  https://spectrum.ieee.org/data-center-dc-2676581047 (accessed 7 Dec 2026)
- Rasmussen, N., "Eco-mode: Benefits and Risks of Energy-saving Modes of
  UPS Operation", Schneider Electric White Paper 157, Rev 3 (2014)
  (accessed 7 Dec 2026)