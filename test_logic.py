"""Unit tests for Elmer-RF logic functions."""
import math
import pytest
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


# ── calculate_impedance ─────────────────────────────────────────────

class TestCalculateImpedance:
    def test_inductive_reactance(self):
        # XL = 2π * 14e6 * 10e-6 = 879.65 Ω
        result = calculate_impedance_logic(14.0, l_uh=10.0)
        assert "XL" in result
        assert "879.65" in result

    def test_capacitive_reactance(self):
        # XC = 1 / (2π * 14e6 * 100e-12) = 113.68 Ω
        result = calculate_impedance_logic(14.0, c_pf=100.0)
        assert "XC" in result
        assert "113.68" in result

    def test_inductive_q_factor(self):
        # XL = 879.65 Ω, Q = 879.65 / 10 = 87.965 ≈ 87.96
        result = calculate_impedance_logic(14.0, l_uh=10.0, r_ohms=10.0)
        assert "XL" in result
        assert "879.65" in result
        assert "Q-factor" in result
        assert "87.96" in result

    def test_capacitive_q_factor(self):
        # XC = 113.68 Ω, Q = 113.68 / 5 = 22.74
        result = calculate_impedance_logic(14.0, c_pf=100.0, r_ohms=5.0)
        assert "XC" in result
        assert "113.68" in result
        assert "Q-factor" in result
        assert "22.74" in result

    def test_error_negative_resistance(self):
        result = calculate_impedance_logic(14.0, l_uh=10.0, r_ohms=-5.0)
        assert "Error" in result

    def test_error_both_provided(self):
        result = calculate_impedance_logic(14.0, l_uh=10.0, c_pf=100.0)
        assert "Error" in result

    def test_error_none_provided(self):
        result = calculate_impedance_logic(14.0)
        assert "Error" in result

    def test_error_negative_frequency(self):
        result = calculate_impedance_logic(-1.0, l_uh=10.0)
        assert "Error" in result

    def test_error_negative_inductance(self):
        result = calculate_impedance_logic(14.0, l_uh=-5.0)
        assert "Error" in result

    def test_error_zero_capacitance(self):
        result = calculate_impedance_logic(14.0, c_pf=0.0)
        assert "Error" in result


# ── calculate_resonance ─────────────────────────────────────────────

class TestCalculateResonance:
    def test_known_resonance(self):
        # f0 = 1 / (2π √(10e-6 * 100e-12)) ≈ 5.0329 MHz
        result = calculate_resonance_logic(10.0, 100.0)
        assert "5.0329" in result

    def test_error_zero_inductance(self):
        result = calculate_resonance_logic(0.0, 100.0)
        assert "Error" in result

    def test_error_negative_capacitance(self):
        result = calculate_resonance_logic(10.0, -50.0)
        assert "Error" in result


# ── design_low_pass_pi ──────────────────────────────────────────────

class TestDesignLowPassPi:
    def test_7mhz_50ohm(self):
        result = design_low_pass_pi_logic(7.0)
        assert "C1:" in result
        assert "L:" in result
        assert "C2:" in result
        assert "Butterworth" in result

    def test_error_zero_frequency(self):
        result = design_low_pass_pi_logic(0.0)
        assert "Error" in result

    def test_error_negative_impedance(self):
        result = design_low_pass_pi_logic(7.0, z_ohms=-50)
        assert "Error" in result

    def test_symmetry(self):
        """C1 and C2 should be equal in a Butterworth Pi filter."""
        result = design_low_pass_pi_logic(7.0)
        lines = result.strip().split("\n")
        c1_val = lines[1].split(":")[1].strip()
        c2_val = lines[3].split(":")[1].strip()
        assert c1_val == c2_val


# ── toroid_calculator ───────────────────────────────────────────────

# ── electronic_schematic_generator ────────────────────────────────────────

class TestElectronicSchematicGenerator:
    def test_resistor_divider(self):
        result = electronic_schematic_generator_logic("resistor_divider")
        assert "[R]" in result
        assert "Vin" in result
        assert "Vout" in result
        assert "GND" in result

    def test_common_emitter_amp(self):
        result = electronic_schematic_generator_logic("common_emitter_amp")
        assert "VCC" in result
        assert "Output" in result
        assert "Input" in result
        assert "GND" in result

    def test_common_collector_amp(self):
        result = electronic_schematic_generator_logic("common_collector_amp")
        assert "VCC" in result
        assert "Output" in result
        assert "Input" in result
        assert "GND" in result

    def test_common_base_amp(self):
        result = electronic_schematic_generator_logic("common_base_amp")
        assert "VCC" in result
        assert "Output" in result
        assert "Input" in result
        assert "GND" in result

    def test_lc_oscillator(self):
        result = electronic_schematic_generator_logic("lc_oscillator")
        assert "[L]" in result
        assert "||" in result
        assert "GND" in result

    def test_low_pass_filter(self):
        result = electronic_schematic_generator_logic("low_pass_filter")
        assert "[L]" in result
        assert "||" in result
        assert "Input" in result
        assert "Output" in result
        assert "GND" in result

    def test_high_pass_filter(self):
        result = electronic_schematic_generator_logic("high_pass_filter")
        assert "||" in result
        assert "[L]" in result
        assert "Input" in result
        assert "Output" in result
        assert "GND" in result

    def test_band_pass_filter(self):
        result = electronic_schematic_generator_logic("band_pass_filter")
        assert "||" in result
        assert "[L]" in result
        assert "Input" in result
        assert "Output" in result
        assert "GND" in result

    def test_impedance_matching(self):
        result = electronic_schematic_generator_logic("impedance_matching")
        assert "[L]" in result
        assert "||" in result
        assert "Zs" in result
        assert "Zl" in result

    def test_push_pull_amp(self):
        result = electronic_schematic_generator_logic("push_pull_amp")
        assert "VCC" in result
        assert "GND" in result

    def test_differential_amp(self):
        result = electronic_schematic_generator_logic("differential_amp")
        assert "VCC" in result
        assert "GND" in result
        assert "+" in result
        assert "-" in result

    def test_current_mirror(self):
        result = electronic_schematic_generator_logic("current_mirror")
        assert "VCC" in result
        assert "GND" in result
        assert "Output" in result

    def test_pi_filter(self):
        result = electronic_schematic_generator_logic("pi_filter")
        assert "[L]" in result
        assert "[C1]" in result
        assert "[C2]" in result
        assert "GND" in result

    def test_t_filter(self):
        result = electronic_schematic_generator_logic("t_filter")
        assert "[L1]" in result
        assert "[L2]" in result
        assert "[C]" in result
        assert "GND" in result

    def test_bridge_rectifier(self):
        result = electronic_schematic_generator_logic("bridge_rectifier")
        assert "AC1" in result
        assert "AC2" in result
        assert "/ \\" in result
        assert "---" in result

    def test_half_wave_rectifier(self):
        result = electronic_schematic_generator_logic("half_wave_rectifier")
        assert "AC" in result
        assert "|>|" in result
        assert "DC Out" in result
        assert "GND" in result

    def test_zener_regulator(self):
        result = electronic_schematic_generator_logic("zener_regulator")
        assert "Vin" in result
        assert "Vout" in result
        assert "(Zener)" in result
        assert "GND" in result

    def test_superhet_receiver(self):
        result = electronic_schematic_generator_logic("superhet_receiver")
        assert "Ant" in result
        assert "Mixer" in result
        assert "IF Filter" in result
        assert "VFO/LO" in result

    def test_dipole_antenna(self):
        result = electronic_schematic_generator_logic("dipole_antenna")
        assert "Coax" in result
        assert "λ/2" in result
        assert "Transmitter" in result

    def test_error_unsupported_circuit(self):
        result = electronic_schematic_generator_logic("invalid_circuit")
        assert "Error: Unsupported circuit type" in result

    def test_with_custom_components(self):
        components = {"VCC": "12V", "RC": "4.7k", "RE": "1k"}
        result = electronic_schematic_generator_logic("common_emitter_amp", components)
        assert "12V" in result
        assert "4.7k" in result
        assert "1k" in result

    def test_without_labels(self):
        result = electronic_schematic_generator_logic("resistor_divider", labels=False)
        # Should still have basic structure but fewer labels
        assert "[R]" in result
        assert "Vin" in result  # Some labels are part of the structure


# ── amplifier_bias_calculator ────────────────────────────────────────────

class TestAmplifierBiasCalculator:
    def test_basic_bias_calculation(self):
        # 12V supply, 2mA collector current, beta=100
        result = amplifier_bias_calculator_logic(12.0, 2.0, 100)
        assert "Common Emitter Amplifier Bias Calculation" in result
        assert "IC = 2.00 mA" in result
        assert "IB = 0.02 mA" in result
        assert "RE = " in result and "RC = " in result
        assert "R1 = " in result and "R2 = " in result
        assert "VCE = " in result and "VE = " in result
        assert "gm = " in result and "Av) ≈ " in result

    def test_with_custom_resistors(self):
        # Test with specified RE and RC
        result = amplifier_bias_calculator_logic(12.0, 1.0, 150, re_ohms=1000, rc_ohms=4700)
        assert "RE = 1000 Ω" in result
        assert "RC = 4700 Ω" in result
        assert "IC = 1.00 mA" in result

    def test_different_beta(self):
        # Test with different beta value
        result = amplifier_bias_calculator_logic(9.0, 1.5, 50)
        assert "IB = " in result
        ib_value = float(result.split("IB = ")[1].split(" mA")[0])
        # With beta=50, IB should be higher than with beta=100
        assert ib_value > 0.01  # Should be around 0.03mA for beta=50

    def test_error_negative_voltage(self):
        result = amplifier_bias_calculator_logic(-12.0, 2.0, 100)
        assert "Error: Supply voltage must be positive" in result

    def test_error_negative_current(self):
        result = amplifier_bias_calculator_logic(12.0, -1.0, 100)
        assert "Error: Collector current must be positive" in result

    def test_error_negative_beta(self):
        result = amplifier_bias_calculator_logic(12.0, 2.0, -100)
        assert "Error: Beta must be positive" in result

    def test_error_negative_resistors(self):
        result = amplifier_bias_calculator_logic(12.0, 2.0, 100, re_ohms=-100)
        assert "Error: Emitter resistor must be non-negative" in result

    def test_power_calculations(self):
        # Verify power calculations are present
        result = amplifier_bias_calculator_logic(12.0, 2.0, 100)
        assert "Power Dissipation:" in result
        assert "mW" in result
        assert "Total:" in result

    def test_voltage_gain_estimation(self):
        # Verify voltage gain is calculated
        result = amplifier_bias_calculator_logic(12.0, 2.0, 100)
        assert "Estimated Voltage Gain (Av) ≈ " in result
        # Gain should be negative (inverting amplifier)
        gain_str = result.split("Av) ≈ ")[1].split()[0]
        gain_value = float(gain_str)
        assert gain_value < 0  # Should be negative for common emitter


# ── impedance_matching_network ────────────────────────────────────────────

class TestImpedanceMatchingNetwork:
    def test_l_network_high_pass(self):
        # 50Ω to 200Ω at 7 MHz - should use high-pass configuration
        result = impedance_matching_network_logic(7.0, 50.0, 200.0, "L-network")
        assert "High-Pass Configuration" in result
        assert "Series Capacitor" in result
        assert "Shunt Inductor" in result
        # Verify component values are reasonable
        assert "pF" in result and "uH" in result

    def test_l_network_low_pass(self):
        # 50Ω to 10Ω at 14 MHz - should use low-pass configuration
        result = impedance_matching_network_logic(14.0, 50.0, 10.0, "L-network")
        assert "Low-Pass Configuration" in result
        assert "Series Inductor" in result
        assert "Shunt Capacitor" in result
        # Verify component values are reasonable
        assert "uH" in result and "pF" in result

    def test_pi_network(self):
        # 50Ω to 75Ω at 3.5 MHz
        result = impedance_matching_network_logic(3.5, 50.0, 75.0, "Pi-network")
        assert "Pi-Network" in result
        assert "C1:" in result and "L2:" in result and "C3:" in result

    def test_t_network(self):
        # 50Ω to 25Ω at 21 MHz
        result = impedance_matching_network_logic(21.0, 50.0, 25.0, "T-network")
        assert "T-Network" in result
        assert "C1:" in result and "L2:" in result and "C3:" in result

    def test_error_negative_values(self):
        result = impedance_matching_network_logic(-1.0, 50.0, 100.0)
        assert "Error" in result

    def test_error_zero_impedance(self):
        result = impedance_matching_network_logic(7.0, 0.0, 100.0)
        assert "Error" in result

    def test_error_unsupported_topology(self):
        result = impedance_matching_network_logic(7.0, 50.0, 100.0, "Invalid")
        assert "Error" in result

    def test_q_factor_calculation(self):
        # Test that Q-factor is calculated and reasonable
        result = impedance_matching_network_logic(7.0, 50.0, 200.0, "L-network")
        assert "Q-factor:" in result
        q_value = float(result.split("Q-factor:")[1].strip())
        assert q_value > 0  # Q-factor should be positive

    def test_symmetry_when_z_source_equals_z_load(self):
        # When source = load, no matching is needed
        result = impedance_matching_network_logic(7.0, 50.0, 50.0, "L-network")
        assert "No matching needed" in result


class TestToroidCalculator:
    def test_t37_6(self):
        # AL=3.0 nH/N², 10 turns → 300 nH = 0.30 uH
        result = toroid_calculator_logic(10, "T37-6")
        assert "0.30 uH" in result
        assert "Max Frequency: 30.0 MHz" in result

    def test_t50_2(self):
        # AL=4.9, 20 turns → 4.9*400 = 1960 nH = 1.96 uH
        result = toroid_calculator_logic(20, "T50-2")
        assert "1.96 uH" in result
        assert "Max Frequency: 30.0 MHz" in result

    def test_ft37_43(self):
        # AL=350, 5 turns → 350*25 = 8750 nH = 8.75 uH
        result = toroid_calculator_logic(5, "FT37-43")
        assert "8.75 uH" in result
        assert "Max Frequency: 10.0 MHz" in result

    def test_new_cores_t68_2(self):
        # AL=2.0, 15 turns → 2.0*225 = 450 nH = 0.45 uH
        result = toroid_calculator_logic(15, "T68-2")
        assert "0.45 uH" in result
        assert "Max Frequency: 30.0 MHz" in result

    def test_new_cores_t80_2(self):
        # AL=2.5, 15 turns → 2.5*225 = 562.5 nH = 0.56 uH
        result = toroid_calculator_logic(15, "T80-2")
        assert "0.56 uH" in result
        assert "Max Frequency: 30.0 MHz" in result

    def test_new_cores_t106_2(self):
        # AL=3.0, 20 turns → 3.0*400 = 1200 nH = 1.20 uH
        result = toroid_calculator_logic(20, "T106-2")
        assert "1.20 uH" in result
        assert "Max Frequency: 30.0 MHz" in result

    def test_new_cores_t130_2(self):
        # AL=4.0, 20 turns → 4.0*400 = 1600 nH = 1.60 uH
        result = toroid_calculator_logic(20, "T130-2")
        assert "1.60 uH" in result
        assert "Max Frequency: 30.0 MHz" in result

    def test_ferrite_mix_61(self):
        # AL=30.0, 10 turns → 30.0*100 = 3000 nH = 3.00 uH
        result = toroid_calculator_logic(10, "FT68-61")
        assert "3.00 uH" in result
        assert "Max Frequency: 50.0 MHz" in result

    def test_ferrite_mix_64(self):
        # AL=125.0, 8 turns → 125.0*64 = 8000 nH = 8.00 uH
        result = toroid_calculator_logic(8, "FT106-64")
        assert "8.00 uH" in result
        assert "Max Frequency: 50.0 MHz" in result

    def test_ferrite_mix_67(self):
        # AL=40.0, 12 turns → 40.0*144 = 5760 nH = 5.76 uH
        result = toroid_calculator_logic(12, "FT130-67")
        assert "5.76 uH" in result
        assert "Max Frequency: 50.0 MHz" in result

    def test_uhf_vhf_cores_t25_6(self):
        # AL=1.5, 15 turns → 1.5*225 = 337.5 nH = 0.34 uH
        result = toroid_calculator_logic(15, "T25-6")
        assert "0.34 uH" in result
        assert "Max Frequency: 100.0 MHz" in result

    def test_uhf_vhf_cores_t30_6(self):
        # AL=2.0, 15 turns → 2.0*225 = 450 nH = 0.45 uH
        result = toroid_calculator_logic(15, "T30-6")
        assert "0.45 uH" in result
        assert "Max Frequency: 100.0 MHz" in result

    def test_uhf_vhf_cores_t50_6(self):
        # AL=4.0, 10 turns → 4.0*100 = 400 nH = 0.40 uH
        result = toroid_calculator_logic(10, "T50-6")
        assert "0.40 uH" in result
        assert "Max Frequency: 100.0 MHz" in result

    def test_uhf_vhf_ferrite_ft23_43(self):
        # AL=150.0, 5 turns → 150.0*25 = 3750 nH = 3.75 uH
        result = toroid_calculator_logic(5, "FT23-43")
        assert "3.75 uH" in result
        assert "Max Frequency: 500.0 MHz" in result

    def test_uhf_vhf_ferrite_ft23_61(self):
        # AL=20.0, 8 turns → 20.0*64 = 1280 nH = 1.28 uH
        result = toroid_calculator_logic(8, "FT23-61")
        assert "1.28 uH" in result
        assert "Max Frequency: 200.0 MHz" in result

    def test_uhf_vhf_ferrite_ft23_73(self):
        # AL=25.0, 6 turns → 25.0*36 = 900 nH = 0.90 uH
        result = toroid_calculator_logic(6, "FT23-73")
        assert "0.90 uH" in result
        assert "Max Frequency: 300.0 MHz" in result

    def test_uhf_vhf_ferrite_ft37_75(self):
        # AL=35.0, 10 turns → 35.0*100 = 3500 nH = 3.50 uH
        result = toroid_calculator_logic(10, "FT37-75")
        assert "3.50 uH" in result
        assert "Max Frequency: 200.0 MHz" in result

    def test_uhf_vhf_ferrite_ft50_75(self):
        # AL=45.0, 8 turns → 45.0*64 = 2880 nH = 2.88 uH
        result = toroid_calculator_logic(8, "FT50-75")
        assert "2.88 uH" in result
        assert "Max Frequency: 300.0 MHz" in result

    def test_error_unknown_core(self):
        result = toroid_calculator_logic(10, "UNKNOWN")
        assert "Error" in result

    def test_error_zero_turns(self):
        result = toroid_calculator_logic(0, "T37-6")
        assert "Error" in result


# ── db_power_converter ──────────────────────────────────────────────

class TestDbPowerConverter:
    def test_1w_to_dbm(self):
        result = db_power_converter_logic(1.0, "to_dbm")
        assert "30.00 dBm" in result

    def test_10w_to_dbm(self):
        result = db_power_converter_logic(10.0, "to_dbm")
        assert "40.00 dBm" in result

    def test_30dbm_to_watts(self):
        result = db_power_converter_logic(30.0, "to_watts")
        assert "1.000000 W" in result

    def test_error_zero_watts(self):
        result = db_power_converter_logic(0.0, "to_dbm")
        assert "Error" in result

    def test_error_invalid_direction(self):
        result = db_power_converter_logic(10.0, "invalid")
        assert "Error" in result

    def test_roundtrip(self):
        """W → dBm → W should return the original value."""
        original_w = 5.0
        dbm_result = db_power_converter_logic(original_w, "to_dbm")
        dbm_val = float(dbm_result.split("=")[1].strip().split(" ")[0])
        w_result = db_power_converter_logic(dbm_val, "to_watts")
        w_val = float(w_result.split("=")[1].strip().split(" ")[0])
        assert abs(w_val - original_w) < 1e-2


# ── ohm_law ─────────────────────────────────────────────────────────

class TestOhmLaw:
    def test_from_u_and_i(self):
        # U=10, I=2 → R=5, P=20
        result = ohm_law_logic(u=10, i=2)
        assert "P = 20.0000 W" in result
        assert "R = 5.0000 Ohm" in result

    def test_from_u_and_r(self):
        # U=10, R=5 → I=2, P=20
        result = ohm_law_logic(u=10, r=5)
        assert "I = 2.0000 A" in result
        assert "P = 20.0000 W" in result

    def test_from_u_and_p(self):
        # U=10, P=20 → I=2, R=5
        result = ohm_law_logic(u=10, p=20)
        assert "I = 2.0000 A" in result
        assert "R = 5.0000 Ohm" in result

    def test_from_i_and_r(self):
        # I=2, R=5 → U=10, P=20
        result = ohm_law_logic(i=2, r=5)
        assert "U = 10.0000 V" in result
        assert "P = 20.0000 W" in result

    def test_from_i_and_p(self):
        # I=2, P=20 → U=10, R=5
        result = ohm_law_logic(i=2, p=20)
        assert "U = 10.0000 V" in result
        assert "R = 5.0000 Ohm" in result

    def test_from_p_and_r(self):
        # P=20, R=5 → I=2, U=10
        result = ohm_law_logic(p=20, r=5)
        assert "I = 2.0000 A" in result
        assert "U = 10.0000 V" in result

    def test_error_too_few_values(self):
        result = ohm_law_logic(u=10)
        assert "Error" in result

    def test_error_too_many_values(self):
        result = ohm_law_logic(u=10, i=2, r=5)
        assert "Error" in result

    def test_error_all_none(self):
        result = ohm_law_logic()
        assert "Error" in result

    def test_error_divide_by_zero_current(self):
        result = ohm_law_logic(u=10, i=0)
        assert "Error" in result

    def test_error_zero_resistance(self):
        result = ohm_law_logic(u=10, r=0)
        assert "Error" in result


# ── MCP Schema Validation ───────────────────────────────────────────

class TestMCPSchema:
    """Validates that FastMCP generates valid JSON schemas for all tools."""

    @pytest.fixture
    def mcp_server(self):
        from server import mcp
        return mcp

    def test_all_tools_have_valid_input_schema(self, mcp_server):
        """Ensure every tool produces a compilable JSON input schema."""
        import jsonschema

        for tool_name, tool in mcp_server._tool_manager._tools.items():
            mcp_tool = tool.to_mcp_tool()
            schema = mcp_tool.inputSchema
            assert schema is not None, f"Tool {tool_name} has no input schema"
            assert "type" in schema, (
                f"Tool {tool_name} input schema missing 'type' key: {schema}"
            )
            jsonschema.Draft202012Validator.check_schema(schema)

    def test_no_optional_import_in_server(self):
        """Guard against reintroducing Optional which caused schema issues."""
        import ast
        with open("server.py") as f:
            tree = ast.parse(f.read())
        for node in ast.walk(tree):
            if isinstance(node, ast.ImportFrom):
                if node.module == "typing":
                    imported = [alias.name for alias in node.names]
                    assert "Optional" not in imported, (
                        "Do not use typing.Optional in server.py – use 'X | None' syntax instead"
                    )


class TestMCPResources:
    """Validates that MCP resources are correctly registered and accessible."""

    @pytest.fixture
    def mcp_server(self):
        from server import mcp
        return mcp

    def test_syllabus_resource_registered(self, mcp_server):
        """Ensure the syllabus resource is registered with the correct URI."""
        resource = mcp_server._resource_manager._resources.get("syllabus://hamradio")
        assert resource is not None
        assert str(resource.uri) == "syllabus://hamradio"
        assert "syllabus" in resource.name.lower()

    def test_essential_formulas_resource_registered(self, mcp_server):
        """Ensure the essential-formulas resource is registered."""
        resource = mcp_server._resource_manager._resources.get("essential-formulas://rf-basics")
        assert resource is not None
        assert str(resource.uri) == "essential-formulas://rf-basics"
        assert "formulas" in resource.name.lower() or "formules" in resource.name.lower()
