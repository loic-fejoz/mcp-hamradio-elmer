import math
import cmath

def calculate_impedance_logic(frequency_mhz: float, l_uh: float | None = None, c_pf: float | None = None, r_ohms: float | None = None) -> str:
    """
    Calculates the inductive reactance (XL) or capacitive reactance (XC).
    Optionally calculates Q-factor if resistance is provided.
    """
    if frequency_mhz <= 0:
        return "Error: Frequency must be positive."

    if l_uh is not None and c_pf is not None:
        return "Error: Please provide either Inductance (l_uh) OR Capacitance (c_pf), not both."
    
    if l_uh is None and c_pf is None:
        return "Error: Please provide either Inductance (l_uh) OR Capacitance (c_pf)."

    f = frequency_mhz * 1e6 # Convert to Hz

    if l_uh is not None:
        if l_uh < 0:
            return "Error: Inductance must be non-negative."
        l = l_uh * 1e-6 # Convert to Henry
        xl = 2 * math.pi * f * l
        result = f"Inductive Reactance (XL): {xl:.2f} Ohms"
        
        # Calculate Q-factor if resistance is provided
        if r_ohms is not None:
            if r_ohms <= 0:
                return "Error: Resistance must be positive for Q-factor calculation."
            q_factor = xl / r_ohms
            result += f"\nQ-factor: {q_factor:.2f}"
        
        return result

    if c_pf is not None:
        if c_pf <= 0:
             return "Error: Capacitance must be positive."
        c = c_pf * 1e-12 # Convert to Farad
        xc = 1 / (2 * math.pi * f * c)
        result = f"Capacitive Reactance (XC): {xc:.2f} Ohms"
        
        # Calculate Q-factor if resistance is provided
        if r_ohms is not None:
            if r_ohms <= 0:
                return "Error: Resistance must be positive for Q-factor calculation."
            q_factor = xc / r_ohms
            result += f"\nQ-factor: {q_factor:.2f}"
        
        return result
    
    return "Error: Invalid input."

def calculate_resonance_logic(l_uh: float, c_pf: float) -> str:
    """
    Calculates the resonance frequency f0 for an LC circuit.
    """
    if l_uh <= 0 or c_pf <= 0:
        return "Error: Inductance and Capacitance must be positive."

    l = l_uh * 1e-6
    c = c_pf * 1e-12
    
    try:
        f0_hz = 1 / (2 * math.pi * math.sqrt(l * c))
        f0_mhz = f0_hz / 1e6
        return f"Resonance Frequency: {f0_mhz:.4f} MHz"
    except ValueError:
        return "Error: Invalid calculation."

def design_low_pass_pi_logic(fc_mhz: float, z_ohms: float = 50) -> str:
    """
    Calculates theoretical values for a Butterworth Low-Pass Pi Filter.
    """
    if fc_mhz <= 0 or z_ohms <= 0:
        return "Error: Frequency and Impedance must be positive."

    fc = fc_mhz * 1e6
    omega_c = 2 * math.pi * fc
    
    c1 = 1.0 / (z_ohms * omega_c)
    l2 = 2.0 * z_ohms / omega_c
    c3 = 1.0 / (z_ohms * omega_c)
    
    c1_pf = c1 * 1e12
    l2_uh = l2 * 1e6
    c3_pf = c3 * 1e12
    
    return f"Low-Pass Pi Filter (Butterworth, 3rd order, fc={fc_mhz} MHz, Z={z_ohms} Ohm):\nC1: {c1_pf:.2f} pF\nL: {l2_uh:.2f} uH\nC2: {c3_pf:.2f} pF"



def amplifier_bias_calculator_logic(
    vcc: float, 
    ic_ma: float, 
    beta: float = 100,
    re_ohms: float | None = None,
    rc_ohms: float | None = None
) -> str:
    """
    Calculates bias resistor values for common emitter amplifier.
    
    Args:
        vcc: Supply voltage (V)
        ic_ma: Desired collector current (mA)
        beta: Transistor current gain (default 100)
        re_ohms: Emitter resistor (optional)
        rc_ohms: Collector resistor (optional)
        
    Returns:
        Bias resistor values and operating point analysis
    """
    # Validate inputs
    if vcc <= 0:
        return "Error: Supply voltage must be positive."
    if ic_ma <= 0:
        return "Error: Collector current must be positive."
    if beta <= 0:
        return "Error: Beta must be positive."
    if re_ohms is not None and re_ohms < 0:
        return "Error: Emitter resistor must be non-negative."
    if rc_ohms is not None and rc_ohms < 0:
        return "Error: Collector resistor must be non-negative."
    
    ic = ic_ma * 1e-3  # Convert mA to A
    ib = ic / beta     # Base current
    
    # Calculate emitter resistor if not provided
    if re_ohms is None:
        # Typical design: RE provides ~1-2V drop for stability
        re_ohms = min(2.0 / ic, 0.2 * vcc / ic)  # Limit to 20% of VCC
    
    re = re_ohms
    ve = ic * re  # Emitter voltage
    
    # Base voltage (VE + 0.7V for silicon transistor)
    vb = ve + 0.7
    
    # Calculate base bias resistors (voltage divider)
    # Rule of thumb: IB should be ~10x base current from divider
    ib_divider = ib * 10  # Divider current
    
    # Upper resistor (R1)
    r1 = (vcc - vb) / ib_divider
    # Lower resistor (R2)
    r2 = vb / ib_divider
    
    # Calculate collector resistor if not provided
    if rc_ohms is None:
        # Typical design: RC provides ~50% of VCC drop
        rc_ohms = (vcc - ve - 0.2) / ic  # Leave 0.2V for CE saturation
    
    rc = rc_ohms
    vc = vcc - ic * rc  # Collector voltage
    
    # Power calculations
    p_re = (ic ** 2) * re      # Power dissipated in RE
    p_rc = (ic ** 2) * rc      # Power dissipated in RC
    p_r1 = ((vcc - vb) ** 2) / r1  # Power dissipated in R1
    p_r2 = (vb ** 2) / r2        # Power dissipated in R2
    p_total = ic * vcc          # Total power from supply
    
    # Small signal parameters
    gm = ic / 0.026  # Transconductance (A/V)
    ro = 100000      # Output resistance (typical for small signal transistors)
    
    # Voltage gain estimation
    rc_parallel_ro = (rc * ro) / (rc + ro)  # Parallel resistance
    av = -gm * rc_parallel_ro
    
    return (f"Common Emitter Amplifier Bias Calculation:\n\n"
            f"Operating Point:\n"
            f"  IC = {ic * 1000:.2f} mA\n"
            f"  IB = {ib * 1000:.2f} mA\n"
            f"  VCE = {vc - ve:.2f} V\n"
            f"  VE = {ve:.2f} V\n"
            f"  VC = {vc:.2f} V\n"
            f"  VB = {vb:.2f} V\n\n"
            f"Resistor Values:\n"
            f"  RE = {re:.0f} Ω\n"
            f"  RC = {rc:.0f} Ω\n"
            f"  R1 = {r1:.0f} Ω\n"
            f"  R2 = {r2:.0f} Ω\n\n"
            f"Power Dissipation:\n"
            f"  RE: {p_re * 1000:.2f} mW\n"
            f"  RC: {p_rc * 1000:.2f} mW\n"
            f"  R1: {p_r1 * 1000:.2f} mW\n"
            f"  R2: {p_r2 * 1000:.2f} mW\n"
            f"  Total: {p_total * 1000:.2f} mW\n\n"
            f"Small Signal Parameters:\n"
            f"  gm = {gm:.2f} S\n"
            f"  ro ≈ {ro:.0f} Ω\n"
            f"  Estimated Voltage Gain (Av) ≈ {av:.1f}")


def impedance_matching_network_logic(f_mhz: float, z_source: float, z_load: float, topology: str = "L-network") -> str:
    """
    Calculates component values for impedance matching networks.
    
    Supports:
    - L-network (series L + shunt C or series C + shunt L)
    - Pi-network
    - T-network
    
    Args:
        f_mhz: Frequency in MHz
        z_source: Source impedance (Ohms)
        z_load: Load impedance (Ohms)
        topology: Network type
        
    Returns:
        Component values and matching efficiency
    """
    if f_mhz <= 0 or z_source <= 0 or z_load <= 0:
        return "Error: Frequency and impedances must be positive."
    
    if topology not in ["L-network", "Pi-network", "T-network"]:
        return f"Error: Unsupported topology. Supported: L-network, Pi-network, T-network"
    
    f = f_mhz * 1e6  # Convert to Hz
    omega = 2 * math.pi * f
    
    # Handle trivial case where no matching is needed
    if abs(z_source - z_load) < 1e-6:  # Allow for floating point tolerance
        return "No matching needed: source and load impedances are already matched."
    
    if topology == "L-network":
        return calculate_l_network(z_source, z_load, omega)
    elif topology == "Pi-network":
        return calculate_pi_network(z_source, z_load, omega)
    elif topology == "T-network":
        return calculate_t_network(z_source, z_load, omega)
    
    return "Error: Invalid topology."


def calculate_l_network(z_source: float, z_load: float, omega: float) -> str:
    """Calculate L-network matching components."""
    if z_load > z_source:
        # High-pass configuration: series capacitor, shunt inductor
        q = math.sqrt((z_load / z_source) - 1)
        c_series = 1 / (omega * z_source * q)
        l_shunt = z_load / (omega * q)
        return (f"L-Network (High-Pass Configuration for Z_load > Z_source):\n"
                f"Series Capacitor (C1): {c_series * 1e12:.2f} pF\n"
                f"Shunt Inductor (L2): {l_shunt * 1e6:.2f} uH\n"
                f"Q-factor: {q:.2f}")
    else:
        # Low-pass configuration: series inductor, shunt capacitor
        q = math.sqrt((z_source / z_load) - 1)
        l_series = z_source * q / omega
        c_shunt = q / (omega * z_load)
        return (f"L-Network (Low-Pass Configuration for Z_load < Z_source):\n"
                f"Series Inductor (L1): {l_series * 1e6:.2f} uH\n"
                f"Shunt Capacitor (C2): {c_shunt * 1e12:.2f} pF\n"
                f"Q-factor: {q:.2f}")


def calculate_pi_network(z_source: float, z_load: float, omega: float) -> str:
    """Calculate Pi-network matching components."""
    if z_load > z_source:
        q = math.sqrt(z_load / z_source - 1)
        c1 = q / (omega * z_source)
        l2 = z_source * q / omega
        # Fixed calculation for C3 to ensure positive value
        c3 = (q * z_load) / (omega * (z_load * z_source - z_source**2))
        return (f"Pi-Network (Z_load > Z_source):\n"
                f"C1: {c1 * 1e12:.2f} pF\n"
                f"L2: {l2 * 1e6:.2f} uH\n"
                f"C3: {c3 * 1e12:.2f} pF\n"
                f"Q-factor: {q:.2f}")
    else:
        q = math.sqrt(z_source / z_load - 1)
        l1 = z_source * q / omega
        c2 = q / (omega * z_source)
        l3 = (z_source / q**2 - z_load) / (omega * q)
        return (f"Pi-Network (Z_load < Z_source):\n"
                f"L1: {l1 * 1e6:.2f} uH\n"
                f"C2: {c2 * 1e12:.2f} pF\n"
                f"L3: {l3 * 1e6:.2f} uH\n"
                f"Q-factor: {q:.2f}")


def calculate_t_network(z_source: float, z_load: float, omega: float) -> str:
    """Calculate T-network matching components."""
    if z_load > z_source:
        q = math.sqrt(z_load / z_source - 1)
        l1 = z_source * q / omega
        c2 = q / (omega * z_source)
        l3 = (z_load - z_source / q**2) / (omega * q)
        return (f"T-Network (Z_load > Z_source):\n"
                f"L1: {l1 * 1e6:.2f} uH\n"
                f"C2: {c2 * 1e12:.2f} pF\n"
                f"L3: {l3 * 1e6:.2f} uH\n"
                f"Q-factor: {q:.2f}")
    else:
        q = math.sqrt(z_source / z_load - 1)
        c1 = q / (omega * z_source)
        l2 = z_source * q / omega
        c3 = q / (omega * (z_source / q**2 - z_load))
        return (f"T-Network (Z_load < Z_source):\n"
                f"C1: {c1 * 1e12:.2f} pF\n"
                f"L2: {l2 * 1e6:.2f} uH\n"
                f"C3: {c3 * 1e12:.2f} pF\n"
                f"Q-factor: {q:.2f}")


def toroid_calculator_logic(turns: int, core_type: str) -> str:
    """
    Calculates inductance for standard toroids.
    """
    cores = {
        "T25-6": 1.5,    # 1.5 nH/N^2 (VHF/UHF powdered iron)
        "T30-6": 2.0,    # 2.0 nH/N^2 (VHF/UHF powdered iron)
        "T37-6": 3.0,    # 3.0 nH/N^2
        "T50-2": 4.9,    # 4.9 nH/N^2
        "T50-6": 4.0,    # 4.0 nH/N^2 (VHF/UHF powdered iron)
        "T68-2": 2.0,    # 2.0 nH/N^2
        "T80-2": 2.5,    # 2.5 nH/N^2
        "T106-2": 3.0,   # 3.0 nH/N^2
        "T130-2": 4.0,   # 4.0 nH/N^2
        "FT23-43": 150.0, # 150 nH/N^2 (microwave ferrite)
        "FT23-61": 20.0,  # 20 nH/N^2 (UHF ferrite mix 61)
        "FT23-73": 25.0,  # 25 nH/N^2 (UHF ferrite mix 73)
        "FT37-43": 350.0, # 350 nH/N^2
        "FT37-61": 30.0,  # 30 nH/N^2
        "FT37-75": 35.0,  # 35 nH/N^2 (UHF ferrite mix 75)
        "FT50-43": 500.0, # 500 nH/N^2
        "FT50-61": 40.0,  # 40 nH/N^2 (UHF ferrite mix 61)
        "FT50-75": 45.0,  # 45 nH/N^2 (UHF ferrite mix 75)
        "FT68-61": 30.0,  # 30 nH/N^2
        "FT80-61": 40.0,  # 40 nH/N^2
        "FT106-64": 125.0, # 125 nH/N^2
        "FT130-67": 40.0  # 40 nH/N^2
    }
    
    # Maximum frequency ratings for each core type (MHz)
    max_freq = {
        "T25-6": 100.0,   # VHF/UHF
        "T30-6": 100.0,   # VHF/UHF
        "T37-6": 30.0,
        "T50-2": 30.0,
        "T50-6": 100.0,   # VHF/UHF
        "T68-2": 30.0,
        "T80-2": 30.0,
        "T106-2": 30.0,
        "T130-2": 30.0,
        "FT23-43": 500.0, # Microwave
        "FT23-61": 200.0, # UHF
        "FT23-73": 300.0, # UHF
        "FT37-43": 10.0,
        "FT37-61": 50.0,
        "FT37-75": 200.0, # UHF
        "FT50-43": 10.0,
        "FT50-61": 200.0, # UHF
        "FT50-75": 300.0, # UHF
        "FT68-61": 50.0,
        "FT80-61": 50.0,
        "FT106-64": 50.0,
        "FT130-67": 50.0
    }
    
    if turns <= 0:
        return "Error: Number of turns must be positive."
    
    if core_type not in cores:
        return f"Error: Unknown core type. Supported: {', '.join(cores.keys())}"
        
    al = cores[core_type]
    l_nh = al * (turns ** 2)
    l_uh = l_nh / 1000.0
    
    result = f"Core: {core_type}, Turns: {turns}, Inductance: {l_uh:.2f} uH"
    
    # Add maximum frequency rating
    if core_type in max_freq:
        result += f", Max Frequency: {max_freq[core_type]:.1f} MHz"
    
    return result

def db_power_converter_logic(value: float, direction: str = "to_dbm") -> str:
    """
    Converts Power between Watts and dBm.
    """
    if direction == "to_dbm":
        if value <= 0:
            return "Error: Power in Watts must be positive for dBm conversion."
        dbm = 10 * math.log10(value * 1000)
        return f"{value} W = {dbm:.2f} dBm"
    
    elif direction == "to_watts":
        watts = (10 ** (value / 10)) / 1000
        return f"{value} dBm = {watts:.6f} W"
        
    else:
        return 'Error: direction must be "to_dbm" or "to_watts".'

def ohm_law_logic(p: float | None = None, u: float | None = None, r: float | None = None, i: float | None = None) -> str:
    """
    Calculates the missing values from any 2 known values using Ohm's Law
    and the Power Law: P=UI, U=RI, P=RI², P=U²/R.

    Provide exactly 2 values; the other 2 will be computed.
    """
    known = {k: v for k, v in {"p": p, "u": u, "r": r, "i": i}.items() if v is not None}
    if len(known) != 2:
        return "Error: Please provide exactly 2 values to calculate the other 2."

    try:
        # --- Derive all 4 from any pair ---
        if "u" in known and "i" in known:
            if i == 0:
                return "Error: Current is 0, cannot derive R."
            r = u / i
            p = u * i

        elif "u" in known and "r" in known:
            if r == 0:
                return "Error: Resistance is 0, cannot derive I."
            i = u / r
            p = u * i

        elif "u" in known and "p" in known:
            if u == 0:
                return "Error: Voltage is 0, cannot derive R."
            i = p / u
            r = u / i

        elif "i" in known and "r" in known:
            u = r * i
            p = u * i

        elif "i" in known and "p" in known:
            if i == 0:
                return "Error: Current is 0, cannot derive U or R."
            u = p / i
            r = u / i

        elif "p" in known and "r" in known:
            if r == 0:
                return "Error: Resistance is 0, cannot derive I."
            if p < 0:
                return "Error: Power must be non-negative."
            i = math.sqrt(p / r)
            u = r * i

        else:
            return "Error: Unexpected combination."

        return (
            f"P = {p:.4f} W\n"
            f"U = {u:.4f} V\n"
            f"R = {r:.4f} Ohm\n"
            f"I = {i:.4f} A"
        )
    except (ZeroDivisionError, ValueError) as e:
        return f"Error during calculation: {e}"
