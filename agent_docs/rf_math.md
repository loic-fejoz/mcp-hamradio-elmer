# RF Math & Logic

## Unit Consistency
All tools and logic functions MUST adhere to these standard units to prevent calculation errors:

| Magnitude | Unit | Symbol |
| :--- | :--- | :--- |
| Frequency | Megahertz | MHz |
| Inductance | Microhenry | uH |
| Capacitance | Picofarad | pF |
| Resistance | Ohms | Ω |
| Power | Watts | W |
| Tension | Volts | V |

## Key Formulas
Refer to the `essential_formulas` resource in [server.py](file:///home/loic/projets/mcp-hamradio-elmer/server.py) for the source of truth used in teaching responses.

### Implementation Notes:
- **Ohm's Law:** [logic.py:L112](file:///home/loic/projets/mcp-hamradio-elmer/logic.py#L112) implements a matrix-style solver. Any 2 known values calculate the 2 missing ones.
- **Toroids:** Uses fixed AL values for T37-6, T50-2, and FT37-43.
- **Filters:** Implements 3rd order Butterworth Pi filters.
