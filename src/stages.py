"""Loss models for each power conversion stage (grid to chip)."""


#Import area 

def transformer_efficiency(load_fraction, s_rated_kva,pf, p_core_kw, p_sc_kw):
    """
    Efficiency of a distribution transformer at a given load.

    Parameters
    ----------
    load_fraction : float
        x, actual load / rated load (value 0 <= x <= 1)
    s_rated_kva : float
        rated apparent power in kVA (kilavolt-ampere)
    pf : float
        power factor of the load
    p_core_kw : float
        no-load core (eddy + hysterisis) loss in kW (kilawatts)
    p_sc_kw : float
        full-load copper loss found through the Short Circuit test kW
    Returns: 
         efficiency, 0 to 1. 
    Sources: 
        eta = P_out / (P_out + P_core + x^2 * P_SC), UIUC ECE330 Lec 10
    """
    p_out_kw = load_fraction * s_rated_kva * pf
    p_cu_kw = (load_fraction**2) * p_sc_kw
    p_loss_kw = p_core_kw + p_cu_kw
    return(p_out_kw/(p_out_kw + p_loss_kw))


if __name__ == "__main__":
    # Source: Siemens GEAFOL 2000 kVA, 11/0.4 kV (assumptions.csv)
    for x in [0.25, 0.5, 0.75, 1]:
        eta = transformer_efficiency(x, 2000, 0.95, 3.05, 14.45)
        print(f"x = {x:.2f} eta = {eta * 100:.2f} %")

