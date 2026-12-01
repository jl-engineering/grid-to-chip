# grid-to-chip
Modelling loss of AC vs 800 VDC power delivery for 1 MW AI data centre racks


**Question:** For a 1 MW AI rack, how much power is lost between the grid connection and the chips in a conventional AC architecture compared with an 800 VDC architecture, where are the losses, and how much is the difference worth?

## Status
In progress - Week 1: defining the system architectures. 

## Planned method
1. Model both power chains stage by stage, with losses fitted to real datasheet data
2. Derive distribution (cable/busbar) losses from first principles
3. Model one DC-DC stage at device level (Si bs GaN), validated in LTspice
4. Quantify uncertainty (sensibility analysis + Monte Carlo)
5. Translate results into energy, cost and freed compute capacity


All assumptions and their sources: 'data/assumptions.csv'