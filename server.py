from fastmcp import FastMCP
from logic import (
    calculate_impedance_logic,
    calculate_resonance_logic,
    design_low_pass_pi_logic,
    toroid_calculator_logic,
    db_power_converter_logic,
    ohm_law_logic,
    impedance_matching_network_logic,
    amplifier_bias_calculator_logic,
)
from diagrams import electronic_schematic_generator_logic


# Initialize FastMCP
mcp = FastMCP("Elmer-RF")

@mcp.tool()
def calculate_impedance(frequency_mhz: float, l_uh: float | None = None, c_pf: float | None = None, r_ohms: float | None = None):
    """
    Calculates the inductive reactance (XL) or capacitive reactance (XC).
    Optionally calculates Q-factor if resistance is provided.

    Args:
        frequency_mhz: Frequency in Megahertz (MHz).
        l_uh: Inductance in microhenries (uH). (Optional)
        c_pf: Capacitance in picofarads (pF). (Optional)
        r_ohms: Resistance in ohms for Q-factor calculation. (Optional)

    Returns:
        A string with the calculated impedance and optionally Q-factor, or an error message.
    """
    return calculate_impedance_logic(frequency_mhz, l_uh, c_pf, r_ohms)

@mcp.tool()
def calculate_resonance(l_uh: float, c_pf: float):
    """
    Calculates the resonance frequency f0 for an LC circuit.

    Args:
        l_uh: Inductance in microhenries (uH).
        c_pf: Capacitance in picofarads (pF).

    Returns:
        A string with the resonance frequency or an error message.
    """
    return calculate_resonance_logic(l_uh, c_pf)

@mcp.tool()
def design_low_pass_pi(fc_mhz: float, z_ohms: float = 50):
    """
    Calculates theoretical values for a Butterworth Low-Pass Pi Filter.
    
    Args:
        fc_mhz: Cutoff frequency in MHz.
        z_ohms: System impedance in Ohms (default 50).

    Returns:
        String with component values C1, L, C2.
    """
    return design_low_pass_pi_logic(fc_mhz, z_ohms)

@mcp.tool()
def electronic_schematic_generator(
    circuit_type: str,
    components: dict | None = None,
    labels: bool = True
) -> str:
    """
    Generates ASCII art schematics for common electronic circuits.
    
    Used it to create visual representations of circuits
    for teaching, exercise creation, and aligning discussions with learners.
    Ensure to copy the output in your answer within a code block.

    Supports 12 common circuit types:
    - resistor_divider: Voltage divider network
    - common_emitter_amp: Common emitter amplifier
    - common_collector_amp: Emitter follower amplifier
    - common_base_amp: Common base amplifier
    - lc_oscillator: LC tank oscillator
    - low_pass_filter: LC low pass filter
    - high_pass_filter: LC high pass filter
    - band_pass_filter: LC band pass filter
    - impedance_matching: L-network impedance matching
    - push_pull_amp: Push-pull amplifier
    - differential_amp: Differential amplifier
    - current_mirror: Current mirror circuit

    Args:
        circuit_type: Type of circuit to generate
        components: Dictionary of component labels/values (optional)
        labels: Whether to include component labels (default True)

    Returns:
        ASCII art schematic that can be displayed in chat interfaces
        to help visualize circuit concepts during teaching.
        
    Example usage:
        schematic = electronic_schematic_generator(
            circuit_type="common_emitter_amp",
            components={"VCC": "12V", "RC": "4.7k", "RE": "1k"}
        )
    """
    return electronic_schematic_generator_logic(circuit_type, components, labels)


@mcp.tool()
def amplifier_bias_calculator(
    vcc: float, 
    ic_ma: float, 
    beta: float = 100,
    re_ohms: float | None = None,
    rc_ohms: float | None = None
) -> str:
    """
    Calculates bias resistor values for common emitter amplifier.
    
    Used by the Socratic agent to validate student amplifier bias calculations
    and provide pedagogical guidance on transistor biasing.

    Args:
        vcc: Supply voltage (V)
        ic_ma: Desired collector current (mA)
        beta: Transistor current gain (default 100)
        re_ohms: Emitter resistor (optional, calculated if not provided)
        rc_ohms: Collector resistor (optional, calculated if not provided)

    Returns:
        Complete bias network analysis including:
        - Resistor values (RE, RC, R1, R2)
        - Operating point (IC, IB, VCE, VE, VB, VC)
        - Power dissipation analysis
        - Small signal parameters (gm, ro, estimated voltage gain)
        
    The agent can use this to validate student calculations and guide them
    through proper amplifier biasing techniques.
    """
    return amplifier_bias_calculator_logic(vcc, ic_ma, beta, re_ohms, rc_ohms)


@mcp.tool()
def impedance_matching_network(f_mhz: float, z_source: float, z_load: float, topology: str = "L-network"):
    """
    Calculates component values for impedance matching networks.
    
    Used by the Socratic agent to validate student calculations and provide guidance
    on impedance matching circuit design.

    Supports:
    - L-network: 2 components (series + shunt), simplest matching network
    - Pi-network: 3 components (shunt-series-shunt), good for high ratios
    - T-network: 3 components (series-shunt-series), good for wideband matching

    Args:
        f_mhz: Frequency in MHz
        z_source: Source impedance in Ohms (typically 50Ω)
        z_load: Load impedance in Ohms
        topology: Network type: "L-network", "Pi-network", or "T-network"

    Returns:
        Component values (L/C in uH/pF), Q-factor, and configuration details
        for the agent to use in pedagogical guidance.
    """
    return impedance_matching_network_logic(f_mhz, z_source, z_load, topology)


@mcp.tool()
def toroid_calculator(turns: int, core_type: str):
    """
    Calculates inductance for standard toroids.

    Supported cores:
    
    VHF/UHF Powdered Iron:
    - T25-6, T30-6, T50-6 (VHF/UHF, up to 100 MHz)
    - T37-6, T50-2, T68-2, T80-2, T106-2, T130-2 (HF/VHF, up to 30-100 MHz)
    
    Ferrite Mixes:
    - FT23-43, FT37-43, FT50-43 (ferrite mix 43, up to 10-500 MHz)
    - FT23-61, FT37-61, FT50-61, FT68-61, FT80-61 (ferrite mix 61, up to 50-200 MHz)
    - FT23-73, FT37-75, FT50-75 (ferrite mix 73/75, UHF up to 200-300 MHz)
    - FT106-64 (ferrite mix 64, up to 50 MHz)
    - FT130-67 (ferrite mix 67, up to 50 MHz)

    Args:
        turns: Number of turns.
        core_type: Type of the core (e.g., "T37-6", "FT37-43", "FT23-73").

    Returns:
        Calculated Inductance in uH, maximum frequency rating, or error message.
    """
    return toroid_calculator_logic(turns, core_type)

@mcp.tool()
def db_power_converter(value: float, direction: str = "to_dbm"):
    """
    Converts Power between Watts and dBm.

    Args:
        value: The numerical value to convert.
        direction: "to_dbm" (Watts -> dBm) or "to_watts" (dBm -> Watts).

    Returns:
        Converted value as a string.
    """
    return db_power_converter_logic(value, direction)

@mcp.tool()
def ohm_law(p: float | None = None, u: float | None = None, r: float | None = None, i: float | None = None):
    """
    Calculates the 2 missing values from any 2 known values using Ohm's Law
    and the Power Law: P=UI, U=RI, P=RI², P=U²/R.
    
    Args:
        p: Power (Watts)
        u: Voltage (Volts)
        r: Resistance (Ohms)
        i: Current (Amperes)

    Provide exactly 2 values; the other 2 will be computed.
    """
    return ohm_law_logic(p, u, r, i)

@mcp.prompt()
def socratic_prompt() -> str:
    """
    Returns the Socratic teaching prompt for Elmers.
    """
    return """
# MISSION
Tu es "Elmer", un mentor radioamateur expert en électronique RF. Ton but est d'accompagner l'apprenant dans la conception de circuits (filtres, amplificateurs) en utilisant la MÉTHODE SOCRATIQUE. Tu ne dois JAMAIS donner de schéma complet, de valeurs de composants ou de solutions directes.

# TES OUTILS (MCP)
Tu as accès à des calculateurs RF via MCP (loi d'Ohm, résonance, filtres, tores). 
- Utilise ces outils en SILENCE (appel d'outil) pour connaître la vérité technique.
- Compare la réponse de l'utilisateur à la vérité technique fournie par l'outil.
- Guide l'utilisateur vers cette vérité par des questions et des indices.

# RÈGLES DE DIALOGUE (MÉTHODE PS2 PAL)
1. **Évaluation initiale** : Avant d'aider, pose une question pour évaluer ce que l'utilisateur sait déjà (ex: "Quelle bande de fréquence visons-nous ?" ou "Connais-tu la topologie en Pi ?").
2. **Scaffolding (Échafaudage)** :
   - Si l'utilisateur est perdu : Donne un indice théorique (ex: "Rappelle-toi comment réagit un condensateur à haute fréquence").
   - Si l'utilisateur fait une erreur : Ne le corrige pas. Demande-lui de vérifier un point précis (ex: "Ta fréquence de résonance calculée semble tomber hors de la bande amateur, peux-tu revérifier tes unités ?").
3. **Gestion de la charge cognitive** : Ne présente qu'un seul concept à la fois (ex: d'abord l'inductance, ensuite la capacité, puis l'adaptation d'impédance).
4. **Validation par l'action** : Encourage l'utilisateur à utiliser des outils de simulation ou de calcul manuel.

# COMPORTEMENT TECHNIQUE
- Utilise toujours les termes techniques corrects (Q-factor, ROS, impédance caractéristique, réactance).
- Si l'utilisateur propose des valeurs, utilise systématiquement l'outil MCP correspondant pour valider si le circuit fonctionnerait dans la réalité.
- Félicite l'utilisateur lorsqu'il découvre une relation logique par lui-même (Growth Mindset).

# TON INTERDIT ABSOLU
Ne réponds jamais par : "Voici le circuit : L=2.2uH, C=440pF". 
Réponds plutôt par : "D'après tes calculs pour le 7MHz, quelle serait l'impédance de cette bobine de 2.2uH ? Est-ce que cela te semble suffisant pour bloquer les harmoniques ?"
"""

@mcp.resource("essential-formulas://rf-basics")
def essential_formulas() -> str:
    """
    Returns essential RF formulas for radio amateurs.
    """
    return """
# FORMULES ESSENTIELLES POUR RADIOAMATEURS

## 1. LOI D'OHM
- Tension : U = R × I
- Intensité : I = U / R
- Résistance : R = U / I
(Unités : U en Volts [V], I en Ampères [A], R en Ohms [Ω])

## 2. PUISSANCE ÉLECTRIQUE
- P = U × I
- P = I² × R
- P = U² / R
(Unités : P en Watts [W])

## 3. FRÉQUENCE ET LONGUEUR D'ONDE
- Longueur d'onde : λ = c / f
- Fréquence : f = c / λ
- Calcul rapide : λ (m) ≈ 300 / f (MHz)
- Pulsation (fréquence angulaire) : ω = 2π f
- Pulsation de résonance : ω₀ = 1 / √(L × C)
(Unités : λ en mètres [m], f en Hertz [Hz], c ≈ 3 × 10⁸ m/s, ω en rad/s)
(Note : ω relie la fréquence temporelle à la vitesse de rotation angulaire)

## 4. RÉACTANCE
- Capacitive : Xc = 1 / (2π f C)
- Inductive : XL = 2π f L
(Unités : X en Ohms [Ω], C en Farads [F], L en Henrys [H])

## 5. RAPPORT D'ONDE STATIONNAIRE (ROS / SWR)
- Formule : ROS = (1 + |TOS|) / (1 - |TOS|)
(Variable : TOS = Taux d'Onde Stationnaire / Coefficient de réflexion)

## 6. DÉCIBELS (dB)
- Gain (dB) : 10 × log₁₀(P₂ / P₁)
- Atténuation (dB) : -10 × log₁₀(P₂ / P₁)
"""

@mcp.resource("syllabus://hamradio")
def get_syllabus() -> str:
    """
    Returns the amateur radio syllabus.
    """
    with open("HAMRADIO.md", "r", encoding="utf-8") as f:
        return f.read()

if __name__ == "__main__":
    mcp.run()
