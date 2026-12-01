# Frozen generic point-neuron model — SP-A09.7

The workstation uses a Pospischil-based educational regular-spiking single-compartment neuron, not a CA1-specific fit. The exact implemented functions are in `frozen_engine.js`, and the numerical fixture is `fixture.json`. See [Pospischil et al. (2008)](https://doi.org/10.1007/s00422-008-0263-8) and the [related Electrophysiology Virtual Lab](https://jramirez-f.github.io/electrophysiology_V_lab.html). The latter is a related educational resource, not a guarantee of an identical fixture.

## Equations

C_m dV/dt = I_app,density − I_Na − I_Kd − I_M − I_L − I_AMPA,density.

- I_Na = g_Na m³h (V − E_Na)
- I_Kd = g_Kd n⁴ (V − E_K)
- I_M = g_M z (V − E_K)
- I_L = g_L (V − E_L)
- Each gate follows dx/dt = (x∞(V) − x)/τ_x(V); see `rates()` for the voltage- and temperature-dependent kinetics.
- Current conversion: pA and nS × mV multiply by 10⁻⁶/area to obtain µA/cm².
- Both AMPA inputs use a normalized double exponential, 0.5 ms rise, 3 ms decay, 0 mV reversal; assigned peak is event-latched from the plasticity state before arrival.
- Upward crossing of 0 mV detects an AP; this is a timing criterion, not the measured physiological threshold.

## Exact fixture

| Quantity | Code key | Value | Unit |
|---|---|---:|---|
| Diameter | `diameter` | 61.4 | µm |
| Length | `length` | 61.4 | µm |
| Membrane area | `area` | 0.00011843678640327375 | cm² |
| Specific membrane capacitance | `cm` | 1.0 | µF/cm² |
| Leak conductance density | `gl` | 0.0205 | mS/cm² |
| Leak reversal | `el` | -70.3 | mV |
| Maximal Na conductance density | `gna` | 56.0 | mS/cm² |
| Na reversal | `ena` | 50.0 | mV |
| Maximal delayed-rectifier K conductance density | `gkd` | 6.0 | mS/cm² |
| K reversal | `ek` | -90.0 | mV |
| Maximal M-current conductance density | `gm` | 0.075 | mS/cm² |
| Kinetic voltage offset (not measured AP threshold) | `vt` | -66.5 | mV |
| M-current kinetic parameter | `tau_max` | 608.0 | ms |
| Temperature | `temperature` | 36.0 | °C |

Initial [V, m, h, n, z]: `[-71.88326710541816, 0.004697776843972393, 0.998971128370242, 0.015093488660825426, 0.024403400092971775]`.

Original educational AP source SHA-256 (normalized LF): `d571dac229247148a06f53e279a8a51d5f72e75463bb862b65307ed22d426d43`.

## Numerical scope

Fixed RK4 with active step 0.0025 ms and quiet step 0.025 ms; event and sampling boundaries are handled by the scheduler in `live.js`. Display sampling is 0.1 ms. SP-A04–A08 validated waveforms and coupling against Python references; SP-A09.7 does not change these numerical files. No explicit calcium channels, dendritic compartments, pumps, or voltage-clamp solver. GB calcium is an effective event-driven variable outside the membrane equations.
