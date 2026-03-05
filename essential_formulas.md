# FORMULES ESSENTIELLES POUR RADIOAMATEURS

## 1. BASES ÉLECTRIQUES
- **Loi d'Ohm :** U = R × I
- **Puissance :** P = U × I = I² × R = U² / R
- **Conductivité (σ) :** 1 / Résistivité (ρ). (Ag > Cu > Au > Al)

## 2. COMPOSANTS RÉACTIFS & RESONANCE
- **Réactance Inductive :** XL = 2π f L
- **Réactance Capacitive :** Xc = 1 / (2π f C)
- **Fréquence de Résonance :** f₀ = 1 / (2π √(L × C))
- **Facteur de Qualité (Q) :** Q = f₀ / BW = XL / R
- **Non-idéalités :** 
    - Condensateurs : ESR (Equivalent Series Resistance), ESL (Equivalent Series Inductance).
    - Bobines : Saturation (Bsat), Hystérésis, Effet de peau.

## 3. SEMICONDUCTEURS
- **BJT :** Vbe ≈ 0.7V pour conduction.
- **FET :** Tension de seuil Vgs_th. Rdson en régime saturé.

## 4. FILTRES & ADAPTATION
- **Topologies :** 
    - L : Simple adaptation.
    - Pi : Adaptation haute impédance (Z), excellent pour harmoniques.
    - T : Adaptation basse impédance (Z).
- **Réponses :** 
    - Butterworth : Platitude maximale.
    - Chebyshev : Pente raide, ondulation en bande passante.
    - Bessel : Retard de groupe linéaire (phase).

## 5. AMPLIFICATEURS
- **Classes :**
    - A : 360° conduction, Linéaire, Rendement 25-50%.
    - B : 180°, Rendement 78.5%, Distorsion de croisement.
    - AB : Compromis linéarité/rendement.
    - C : < 180°, Rendement élevé (>80%), RF uniquement.
- **Paramètres :** Point de compression P1dB, IP3 (Intermodulation).

## 6. TRANSMISSION & ANTENNES
- **Propagation :** λ (m) ≈ 300 / f (MHz).
- **Dipôle λ/2 :** Longueur totale ≈ 142 / f (MHz).
- **ROS / SWR :** (1 + |Γ|) / (1 - |Γ|). Γ = Coeff de réflexion.
- **Réception Superhétérodyne :** f_if = |f_lo ± f_rf|. Fréquence image f_im = f_rf ± 2*f_if.

## 7. DÉCIBELS (dB)
- **Gain Puissance :** 10 × log₁₀(P₂ / P₁)
- **Gain Tension :** 20 × log₁₀(U₂ / U₁)
- **Rappels :** 3dB = Puissance × 2, 6dB = Tension × 2.
