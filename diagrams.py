def electronic_schematic_generator_logic(
    circuit_type: str,
    components: dict | None = None,
    labels: bool = True
) -> str:
    """
    Generates ASCII art schematics for common electronic circuits.
    
    Used by the Socratic agent to create visual representations of circuits
    for teaching and exercise creation.

    Args:
        circuit_type: Type of circuit to generate
        components: Dictionary of component values (optional)
        labels: Whether to include component labels and values
        
    Returns:
        ASCII art schematic with optional component labels
    """
    if circuit_type not in [
        "resistor_divider", "common_emitter_amp", "common_collector_amp",
        "common_base_amp", "lc_oscillator", "low_pass_filter", 
        "high_pass_filter", "band_pass_filter", "impedance_matching",
        "push_pull_amp", "differential_amp", "current_mirror",
        "pi_filter", "t_filter", "bridge_rectifier", "half_wave_rectifier",
        "zener_regulator", "superhet_receiver", "dipole_antenna"
    ]:
        available = ["resistor_divider", "common_emitter_amp", "common_collector_amp",
                     "common_base_amp", "lc_oscillator", "low_pass_filter", 
                     "high_pass_filter", "band_pass_filter", "impedance_matching",
                     "push_pull_amp", "differential_amp", "current_mirror",
                     "pi_filter", "t_filter", "bridge_rectifier", "half_wave_rectifier",
                     "zener_regulator", "superhet_receiver", "dipole_antenna"]
        return f"Error: Unsupported circuit type. Available: {', '.join(available)}"
    
    if components is None:
        components = {}
    
    if circuit_type == "resistor_divider":
        return generate_resistor_divider(components, labels)
    elif circuit_type == "common_emitter_amp":
        return generate_common_emitter_amp(components, labels)
    elif circuit_type == "common_collector_amp":
        return generate_common_collector_amp(components, labels)
    elif circuit_type == "common_base_amp":
        return generate_common_base_amp(components, labels)
    elif circuit_type == "lc_oscillator":
        return generate_lc_oscillator(components, labels)
    elif circuit_type == "low_pass_filter":
        return generate_low_pass_filter(components, labels)
    elif circuit_type == "high_pass_filter":
        return generate_high_pass_filter(components, labels)
    elif circuit_type == "band_pass_filter":
        return generate_band_pass_filter(components, labels)
    elif circuit_type == "impedance_matching":
        return generate_impedance_matching(components, labels)
    elif circuit_type == "push_pull_amp":
        return generate_push_pull_amp(components, labels)
    elif circuit_type == "differential_amp":
        return generate_differential_amp(components, labels)
    elif circuit_type == "current_mirror":
        return generate_current_mirror(components, labels)
    elif circuit_type == "pi_filter":
        return generate_pi_filter(components, labels)
    elif circuit_type == "t_filter":
        return generate_t_filter(components, labels)
    elif circuit_type == "bridge_rectifier":
        return generate_bridge_rectifier(components, labels)
    elif circuit_type == "half_wave_rectifier":
        return generate_half_wave_rectifier(components, labels)
    elif circuit_type == "zener_regulator":
        return generate_zener_regulator(components, labels)
    elif circuit_type == "superhet_receiver":
        return generate_superhet_receiver(components, labels)
    elif circuit_type == "dipole_antenna":
        return generate_dipole_antenna(components, labels)
    
    return "Error: Circuit generation failed."


def generate_resistor_divider(components: dict, labels: bool) -> str:
    """Generate resistor divider schematic."""
    r1 = components.get("R1", "R1")
    r2 = components.get("R2", "R2")
    vin = components.get("Vin", "Vin")
    vout = components.get("Vout", "Vout")
    
    schematic = []
    schematic.append("  +----[R]----+")
    if labels:
        schematic.append(f"  | {r1}      |")
    schematic.append("  |           |")
    schematic.append(f" {vin} o------o {vout}")
    schematic.append("  |           |")
    if labels:
        schematic.append(f"  | {r2}      |")
    schematic.append("  +----[R]----+")
    schematic.append("       GND")
    
    return "\n".join(schematic)


def generate_common_emitter_amp(components: dict, labels: bool) -> str:
    """Generate common emitter amplifier schematic."""
    vcc = components.get("VCC", "VCC")
    rc = components.get("RC", "RC")
    re = components.get("RE", "RE")
    r1 = components.get("R1", "R1")
    r2 = components.get("R2", "R2")
    cin = components.get("Cin", "Cin")
    cout = components.get("Cout", "Cout")
    
    schematic = []
    schematic.append("        +----[R]----+----||----o Output")
    if labels:
        schematic.append(f"        | {rc}       | {cout}")
    schematic.append("        |           |")
    schematic.append("       C        B    |")
    schematic.append("  +----|        |----o")
    if labels:
        schematic.append(f"  | {r1}   |        |")
    schematic.append("  |    [ ]   |")
    schematic.append("  |    >-|   |")
    schematic.append("  |    [ ]   |")
    if labels:
        schematic.append(f"  | {r2}   |        |")
    schematic.append("  +----[R]----+----||----o GND")
    if labels:
        schematic.append(f"        {re}       {cin}")
    schematic.append("        |           |")
    schematic.append(f"       {vcc} o-------o Input")
    
    return "\n".join(schematic)


def generate_common_collector_amp(components: dict, labels: bool) -> str:
    """Generate common collector (emitter follower) amplifier schematic."""
    vcc = components.get("VCC", "VCC")
    rc = components.get("RC", "RC")
    re = components.get("RE", "RE")
    
    schematic = []
    schematic.append(f"       {vcc}")
    schematic.append("        o")
    schematic.append("        |")
    if labels:
        schematic.append(f"       {rc}")
    schematic.append("       [R]")
    schematic.append("        |")
    schematic.append("        o----+---- Output")
    schematic.append("             |")
    schematic.append("            C|")
    schematic.append("  Input o----|>")
    schematic.append("             |")
    schematic.append("            E|")
    if labels:
        schematic.append(f"           {re}")
    schematic.append("           [R]")
    schematic.append("            |")
    schematic.append("           GND")
    
    return "\n".join(schematic)


def generate_common_base_amp(components: dict, labels: bool) -> str:
    """Generate common base amplifier schematic."""
    vcc = components.get("VCC", "VCC")
    rc = components.get("RC", "RC")
    re = components.get("RE", "RE")
    
    schematic = []
    schematic.append(f"       {vcc}")
    schematic.append("        o")
    schematic.append("        |")
    if labels:
        schematic.append(f"       {rc}")
    schematic.append("       [R]")
    schematic.append("        |")
    schematic.append("        o----+---- Output")
    schematic.append("             |")
    schematic.append("            C|")
    schematic.append("  Input o----B|")
    schematic.append("             |")
    schematic.append("            >-|")
    schematic.append("             |")
    schematic.append("            E|")
    if labels:
        schematic.append(f"           {re}")
    schematic.append("           [R]")
    schematic.append("            |")
    schematic.append("           GND")
    
    return "\n".join(schematic)


def generate_lc_oscillator(components: dict, labels: bool) -> str:
    """Generate LC oscillator schematic."""
    l_val = components.get("L", "L")
    c1 = components.get("C1", "C1")
    c2 = components.get("C2", "C2")
    
    schematic = []
    schematic.append("          +----||----+")
    if labels:
        schematic.append(f"          | {c1}    |")
    schematic.append("          |       |")
    schematic.append("         GND     [ ]")
    schematic.append("                 >-|")
    schematic.append("          |     [ ]")
    schematic.append("          |       |")
    if labels:
        schematic.append(f"         {l_val}      {c2}")
    schematic.append("        [L]     ||")
    schematic.append("          |       |")
    schematic.append("         GND     GND")
    
    return "\n".join(schematic)


def generate_low_pass_filter(components: dict, labels: bool) -> str:
    """Generate low pass filter schematic."""
    l_val = components.get("L", "L")
    c = components.get("C", "C")
    
    schematic = []
    schematic.append("  Input o----[L]----+----||----o Output")
    if labels:
        schematic.append(f"         {l_val}       | {c}")
    schematic.append("                   |")
    schematic.append("                  GND")
    
    return "\n".join(schematic)


def generate_high_pass_filter(components: dict, labels: bool) -> str:
    """Generate high pass filter schematic."""
    l_val = components.get("L", "L")
    c = components.get("C", "C")
    
    schematic = []
    schematic.append("  Input o----||----+----[L]----o Output")
    if labels:
        schematic.append(f"         {c}       | {l_val}")
    schematic.append("                   |")
    schematic.append("                  GND")
    
    return "\n".join(schematic)


def generate_band_pass_filter(components: dict, labels: bool) -> str:
    """Generate band pass filter schematic."""
    l1 = components.get("L1", "L1")
    l2 = components.get("L2", "L2")
    c1 = components.get("C1", "C1")
    c2 = components.get("C2", "C2")
    
    schematic = []
    schematic.append("  Input o----||----[L]----+----||----o Output")
    if labels:
        schematic.append(f"         {c1}   {l1}      | {c2}")
    schematic.append("                          |")
    if labels:
        schematic.append(f"                         {l2}")
    schematic.append("                         [L]")
    schematic.append("                          |")
    schematic.append("                         GND")
    
    return "\n".join(schematic)


def generate_impedance_matching(components: dict, labels: bool) -> str:
    """Generate impedance matching network schematic."""
    l_val = components.get("L", "L")
    c = components.get("C", "C")
    z_source = components.get("Z_source", "Zs")
    z_load = components.get("Z_load", "Zl")
    
    schematic = []
    schematic.append(f"  {z_source} o----[L]----+----||----o {z_load}")
    if labels:
        schematic.append(f"         {l_val}       | {c}")
    schematic.append("                   |")
    schematic.append("                  GND")
    
    return "\n".join(schematic)


def generate_push_pull_amp(components: dict, labels: bool) -> str:
    """Generate push-pull amplifier schematic."""
    vcc = components.get("VCC", "VCC")
    
    schematic = []
    schematic.append(f"              {vcc}")
    schematic.append("               o")
    schematic.append("               |")
    schematic.append("              [R]")
    schematic.append("               |")
    schematic.append("               o")
    schematic.append("               |")
    schematic.append("              C|>")
    schematic.append("  Input o----B|>")
    schematic.append("              E|>")
    schematic.append("               |")
    schematic.append("              GND")
    schematic.append("               |")
    schematic.append("              C|>")
    schematic.append("             E|>")
    schematic.append("               |")
    schematic.append("              [R]")
    schematic.append("               |")
    schematic.append("              GND")
    
    return "\n".join(schematic)


def generate_differential_amp(components: dict, labels: bool) -> str:
    """Generate differential amplifier schematic."""
    vcc = components.get("VCC", "VCC")
    re = components.get("RE", "RE")
    
    schematic = []
    schematic.append(f"       {vcc}")
    schematic.append("        o")
    schematic.append("        |")
    schematic.append("       [R]")
    schematic.append("        |")
    schematic.append("        o----+----+----o")
    schematic.append("             |    |")
    schematic.append("            C|   C|")
    schematic.append("  + o-------B|   B|-------o -")
    schematic.append("             |    |")
    schematic.append("            >-|  >-|")
    schematic.append("             |    |")
    schematic.append("            E|   E|")
    if labels:
        schematic.append(f"           {re}")
    schematic.append("           [R]")
    schematic.append("            |")
    schematic.append("           GND")
    
    return "\n".join(schematic)


def generate_current_mirror(components: dict, labels: bool) -> str:
    """Generate current mirror schematic."""
    
    schematic = []
    schematic.append("       VCC")
    schematic.append("        o")
    schematic.append("        |")
    schematic.append("       [R]")
    schematic.append("        |")
    schematic.append("        o----+----o Output")
    schematic.append("             |")
    schematic.append("            C|>")
    schematic.append("             |>")
    schematic.append("            B|>")
    schematic.append("             |>")
    schematic.append("            E|>")
    schematic.append("             |")
    schematic.append("            [R]")
    schematic.append("             |")
    schematic.append("            GND")
    
    return "\n".join(schematic)


def generate_pi_filter(components: dict, labels: bool) -> str:
    """Generate Pi filter schematic."""
    l_val = components.get("L", "L")
    c1 = components.get("C1", "C1")
    c2 = components.get("C2", "C2")
    
    schematic = []
    schematic.append("            [L]")
    schematic.append("  Input o---[MMM]---+---o Output")
    if labels:
        schematic.append(f"            {l_val}     |")
    schematic.append("         |         |")
    schematic.append("        [C1]      [C2]")
    if labels:
        schematic.append(f"        {c1}       {c2}")
    schematic.append("         |         |")
    schematic.append("        GND       GND")
    
    return "\n".join(schematic)


def generate_t_filter(components: dict, labels: bool) -> str:
    """Generate T filter schematic."""
    l1 = components.get("L1", "L1")
    l2 = components.get("L2", "L2")
    c = components.get("C", "C")
    
    schematic = []
    schematic.append("      [L1]      [L2]")
    schematic.append("  In o-[MMM]--+--[MMM]-o Out")
    if labels:
        schematic.append(f"       {l1}     |    {l2}")
    schematic.append("              |")
    schematic.append("             [C]")
    if labels:
        schematic.append(f"             {c}")
    schematic.append("              |")
    schematic.append("             GND")
    
    return "\n".join(schematic)


def generate_bridge_rectifier(components: dict, labels: bool) -> str:
    """Generate bridge rectifier schematic."""
    schematic = []
    schematic.append("          AC1")
    schematic.append("           o")
    schematic.append("           |")
    schematic.append("       +---+---+")
    schematic.append("       |       |")
    schematic.append("      / \\     / \\")
    schematic.append("      ---     ---")
    schematic.append("       |       |")
    schematic.append("  +----+-------+----+")
    schematic.append("  |    |       |    |")
    schematic.append(" / \\  / \\     / \\  / \\")
    schematic.append(" ---  ---     ---  ---")
    schematic.append("  |    |       |    |")
    schematic.append("  +----+---+---+----+")
    schematic.append("           |")
    schematic.append("           o")
    schematic.append("          AC2")
    
    return "\n".join(schematic)


def generate_half_wave_rectifier(components: dict, labels: bool) -> str:
    """Generate half-wave rectifier schematic."""
    schematic = []
    schematic.append("  AC o---|>|---+---o DC Out")
    schematic.append("               |")
    schematic.append("              [C]")
    schematic.append("               |")
    schematic.append("  AC o---------+---o GND")
    
    return "\n".join(schematic)


def generate_zener_regulator(components: dict, labels: bool) -> str:
    """Generate Zener regulator schematic."""
    rs = components.get("Rs", "Rs")
    vz = components.get("Vz", "Vz")
    
    schematic = []
    schematic.append("  Vin o---[Rs]---+---o Vout")
    if labels:
        schematic.append(f"          {rs}    |")
    schematic.append("                / \\")
    schematic.append("                --- (Zener)")
    if labels:
        schematic.append(f"                {vz}")
    schematic.append("                 |")
    schematic.append("                GND")
    
    return "\n".join(schematic)


def generate_superhet_receiver(components: dict, labels: bool) -> str:
    """Generate superheterodyne receiver block diagram."""
    schematic = []
    schematic.append("  Ant -> [RF Amp] -> [Mixer] -> [IF Filter] -> [IF Amp] -> [Det] -> [AF]")
    schematic.append("                        ^")
    schematic.append("                        |")
    schematic.append("                     [VFO/LO]")
    
    return "\n".join(schematic)


def generate_dipole_antenna(components: dict, labels: bool) -> str:
    """Generate dipole antenna schematic."""
    l_val = components.get("Length", "λ/2")
    
    schematic = []
    schematic.append(f"   <---------- {l_val} ---------->")
    schematic.append("   ________________  ________________")
    schematic.append("                   ||")
    schematic.append("                   || (Coax)")
    schematic.append("                   ||")
    schematic.append("                [Transmitter]")
    
    return "\n".join(schematic)
