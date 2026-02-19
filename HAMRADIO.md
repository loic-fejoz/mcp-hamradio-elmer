# SYLLABUS: HAREC (CEPT T/R 61-02) - COMPREHENSIVE LLM KNOWLEDGE BASE

Use this structured dataset to generate Socratic prompts, validate learner technical depth, and propose targeted activities.

## 1. TECHNICAL FOUNDATIONS

### 1.1 Math & Physical Principles
- **Electrical Solver:** 
    - Ohm's Law (U=RI), Power Law (P=UI). Matrix: P=I²R, P=U²/R.
- **Physical Concepts:** 
    - Conductivity (σ = 1/ρ). Ag > Cu > Au > Al.
    - Sources: Batteries (Pb, Li-ion, LiFePO4), Generators (e = -N dΦ/dt), PV cells.
    - Fields: E (V/m), H (A/m). Wave impedance Z₀ = E/H ≈ 377Ω.
- **Signals:** Sinusoidal, Square, Sawtooth. RMS = Vp/√2 (Sine). T = 1/f.
- **Decibels (dB):** P_dB = 10 log(P2/P1). V_dB = 20 log(V2/V1). 3dB = 2x P, 6dB = 2x V.
- **Reactance & Resonance:** XL = 2πfL, XC = 1/(2πfC). f₀ = 1/(2π√LC). Q = f₀/BW = XL/R.

### 1.2 Components & Non-idealities
- **Passive:** 
    - Resistors: Parasitic L/C, TempCo (ppm/K).
    - Capacitors: ESR, ESL, Dielectric absorption, Voltage coefficient.
    - Inductors: Core Saturation (Bsat), Hysteresis, Eddy currents, Skin effect.
- **Transformers:** Vp/Vs = Np/Ns, Ip/Is = Ns/Np, Zp/Zs = (Np/Ns)². Baluns (Current/Voltage).
- **Semiconductors:** 
    - Diodes: Rectifier, Zener (Reverse breakdown), Varicap (C = f(Vr)), PIN (High-speed RF switching).
    - Transistors: BJT (hFE, Vbe=0.7V), FET (Vgs_th, Rdson). SOA, Thermal resistance (Rth).

### 1.3 Power & Management
- **Supplies:** Transformer -> Rectifier (Bridge/Full-wave) -> Filter (C/L-C) -> Regulator (Linear/Switching).
- **Regulation:** Ripple voltage ΔV = I/fC. Zener stability vs temperature.

### 1.4 Circuit Architectures
- **Filters:** 
    - Topologies: L (Simple), Pi (High-Z matching), T (Low-Z matching).
    - Responses: Butterworth (Max Flat), Chebyshev (Steep roll-off, Passband ripple), Bessel (Linear phase/Group delay).
- **Amplifiers:** 
    - Biasing: Base-bias (unstable), Voltage Divider (Common-Emitter standard), Emitter-follower.
    - Classes: A (360° conduction, 25-50% η), B (180°, 78.5% η), AB (Linearity/Efficiency hybrid), C (<180°, >80% η, RF only), D (Switching).
    - Metrics: P1dB, IP3, Harmonic distortion.
- **Synthesis:** PLL (Ref, Phase Det, LPF, VCO, Divider). Capture vs Lock range.
- **DSP:** ADC/DAC (Sampling, Nyquist, Bit-depth/Dynamic range).

## 2. RADIO SYSTEMS

### 2.1 Transmitter
- **Chain:** Master Osc -> Buffer -> Frequency Multiplier -> Driver -> PA -> Filter -> Ant.
- **Modes:** 
    - AM: m = (Amax-Amin)/(Amax+Amin). BW = 2 * faudio.
    - FM: β = Δf/fm. Carson: BW = 2(Δf + fm). Pre-emphasis/De-emphasis.
    - SSB: Balanced Modulator (DSB-SC) -> Crystal/Mechanical Filter.
    - Digital: FT8 (8-FSK), PSK (Phase Shift Keying), RTTY (FSK).

### 2.2 Receiver (Superheterodyne)
- **Stages:** RF Preselector -> Mixer (f_if = |f_lo ± f_rf|) -> IF Filter -> IF Amp (AGC) -> Demodulator -> AF.
- **Performance Measures:**
    - Sensitivity: MDS (Minimum Detectable Signal), Noise Figure (NF).
    - Selectivity: Shape Factor (-60dB/-6dB ratio), Ultimate Rejection.
    - Image Frequency: f_image = f_rf ± 2*f_if. Mitigation via Preselection (high Q).
- **AGC:** Time constants (Attack/Decay) for SSB vs CW.

### 2.3 Antennas & Propagation
- **Metrics:** Gain (dBi/dBd), SWR (Standing Wave Ratio), ERP (Effective Radiated Power).
- **Types:** Dipole (λ/2), Ground Plane (λ/4), Yagi-Uda (Parasitic coupling).
- **Propagation:** Ionosphere (D, E, F layers). Critical Freq, MUF, LUF. Skip Distance. Solar cycle effects.

## 3. OPERATIONS & REGULATIONS

### 3.1 Practice
- **NATO Phonetics:** A-Z list. Q-Codes (QRM, QRN, QRP, QTH, QSL).
- **Procedures:** Calling CQ, PST (Signal/Strength/Tone).
- **Emergency:** SOS, MAYDAY, PAN-PAN. Silence periods.

### 3.2 Rules
- **ITU/CEPT:** T/R 61-01 (Reciprocal), T/R 61-02 (HAREC). 
- **National:** Power limits, Prefix/Suffix ( /P, /M, /MM), Log-keeping (Legal requirement).

### 3.3 Safety & EMC
- **Safety:** High-voltage (Bleeders), Earthing, Mechanical load, Lightning protection.
- **SAR:** MPE (Maximum Permissible Exposure). S = PG / (4πr²).
- **EMC:** Intermod, harmonics, splatter. Rectification effect in non-linear joints.

## SOCRATIC ACTIVITY VECTORS
1. **Design:** "Compare a Pi-filter vs a T-filter for an HF PA. Which is better for suppresssing harmonics?"
2. **Analysis:** "In a 455kHz IF receiver at 7MHz, calculate the image frequency. Why do we hear a broadcast station there?"
3. **Biasing:** "If Vcc=12V and we want Ic=1mA with a 1k emitter resistor, what is the base voltage? Why does RE improve stability?"
