# Ephys Research Lab — Synaptic Plasticity
Project charter and checkpoint ledger v0.1 | 2026-11-30

## Scope
- Level 1: generic point neuron; first development branch (SP-A).
- Level 2: reduced soma–dendrite preparation; later branch (SP-B).
- SP-A: Clopath (2010), Graupner & Brunel (2012).
- SP-B: Dainauskas (2023), Shouval (2002), with separately validated coupling.
- Deferred: BTSP, detailed biochemical signalling, explicit spine and reconstructed morphology.
- Preserve existing educational releases. Python reference first; browser port only after validation. Continuous experiment timeline, accelerated recording and explicit simulation reset.
- Keep original published profiles immutable; new coupled configurations receive separate version IDs. Separate model, synapse, protocol, numerical engine and analysis components. No implied universal plasticity rule.
- Non-commercial licensing goal; do not redistribute third-party code before license review.

## Checkpoints — Branch A
Estimates are active working hours, not delivery commitments. Numerical prototype through A05: 17–29 h; entire A: 38–66 h. At 8–12 h/week, budget roughly 4–9 weeks. Gates below are proposed engineering criteria, not published biological tolerances; freeze comparison metrics before running validation.

| ID | Status | Effort | Acceptance gate |
|---|---|---|---|
| SP-A00 | IN PROGRESS | 2–3 h | Archive source commits and SHA256, papers and corrections; resolve units, parameter profiles, licence and comparison targets. |
| SP-A01 | PENDING | 3–5 h | Original Clopath reference profile; reproduce Fig. 2B pairing-rate dependence; compare numerical points to reference implementation and documented figure uncertainty. |
| SP-A02 | PENDING | 3–5 h | Corrected Graupner–Brunel equations; reproduce Fig. 2C DP; verify event delay, calcium decay, threshold occupancy, UP/DOWN transition probabilities and population efficacy. |
| SP-A03 | PENDING | 2–4 h | Exact event counts and requested arrival times; explicit same-time event ordering, sign convention and actual AP timing; reproducible seed. |
| SP-A04 | PENDING | 4–7 h | Archived AP/synaptic baseline regression with plasticity disabled; replay vs live coupling; report AP waveform sensitivity, no silent refit. |
| SP-A05 | PENDING | 3–5 h | Per-synapse AMPA expression adapter; ideal clamp peak ratios agree with specified weight mapping; stable control and no unintended weight sharing. |
| SP-A06 | PENDING | 4–7 h | Model-specific protocol sweeps; distinguish fit data from held-out data; report sign, magnitude, uncertainty and unsupported protocols. |
| SP-A07 | PENDING | 3–5 h | Independent pathway state; no artificial drift; preserve legitimate heterosynaptic effects; timestep refinement and stochastic confidence intervals. |
| SP-A08 | PENDING | 5–8 h | Python/JS deterministic regression and stochastic statistical agreement; responsive Web Worker; benchmark 30–60 min simulated experiment. |
| SP-A09 | PENDING | 5–9 h | Protocol editor, online recordings, normalized responses, model-specific variables, metadata and CSV export. |
| SP-A10 | PENDING | 4–8 h | Full clean-environment regression; registry, documentation, licensing and release audit. |

## Preliminary acceptance thresholds (to freeze at each gate)
- Deterministic reference comparison: target <=1% relative error for nonzero scalar outputs when a matching numerical implementation exists; use absolute tolerance near zero and report reference solver differences. Figure-only comparisons must account for digitization uncertainty, not impose arbitrary 1% accuracy.
- Timestep refinement: halve dt until endpoint weight and relevant trace metrics change by <=1% or agreed absolute tolerance near zero. Report all deviations.
- Stochastic: compare distributions and estimated transition probabilities with Monte Carlo confidence intervals, not individual trajectories; record ensemble size, seed and solver.
- Ideal voltage clamp with fixed gating: EPSC peak ratio follows the expression mapping within 1% (proposed numerical target).
- Baseline AP regression: use archived original acceptance tests rather than inventing new physiological targets.
- Protocol scheduling: exact integer/event count, time error no more than one numerical step for grid-based events, with measured pre/post AP lag separately reported.

## Reference inventory (preliminary, no execution yet)
### Clopath 2010
- Paper: https://doi.org/10.1038/nn.2479
- ModelDB: https://modeldb.science/144566
- Source: https://github.com/ModelDBRepository/144566
- Files documented in README: VoTriCode/FrequencyDependence.m, VoTriCode/aEIF.m, VoTriCode/VoTri.m, stdp_cc.mod, claudia_pairing.py.
- Companion study: https://doi.org/10.3389/fnsyn.2010.00025 (different fits; do not mix profiles).
- Experimental source: Sjostrom et al. 2001, https://doi.org/10.1016/S0896-6273(01)00542-6.
- First target: Fig. 2B, 15 sets of five pairings at 0.1, 10, 20, 40, 50 Hz, pre/post lag +/-10 ms as documented in NEURON example. Verify inter-train spacing and exact source-specific parameter profile from downloaded files. MATLAB and NEURON versions must be treated as distinct reference implementations until reconciled.
- Licence: unresolved; no explicit licence observed at repository root in initial review. Reference use only until clarified.

### Graupner & Brunel 2012
- Paper: https://doi.org/10.1073/pnas.1109359109
- Mandatory correction: https://doi.org/10.1073/pnas.1220044110
- Source: https://github.com/mgraupe/CalciumBasedPlasticityModel (Graupner2012PNAS subdirectory, timeAboveThreshold, parameter_fit_solutions.py, synapticChange.py; inventory to verify locally).
- Independent example: https://brian2.readthedocs.io/en/2.5.1/examples/frompapers.Graupner_Brunel_2012.html (Fig. 2C DP; example parameters to cross-check against original).
- Licence: repository README declares GPLv3. Do not copy/port GPL source into an NC-licensed combined distribution. Independently implement mathematical model from publication or obtain permission / choose compatible licensing. Review data rights separately.
- First target: Fig. 2C DP; validate normalized calcium and threshold occupancy; original model efficacy rho is not directly normalized AMPA conductance. Verify population UP/DOWN mapping and baseline.

## Immediate local setup (Windows Anaconda Prompt)
Use a new environment; no update to base required. Git must be installed. Run from a new work folder, not the existing simulator repo.

```bat
mkdir Synaptic_Plasticity
cd Synaptic_Plasticity
conda create -n synaptic-plasticity python=3.11 pip -y
conda activate synaptic-plasticity
python -m pip install numpy scipy matplotlib
mkdir references
 git clone https://github.com/ModelDBRepository/144566.git references\clopath2010
 git clone https://github.com/mgraupe/CalciumBasedPlasticityModel.git references\graupner2012
 git -C references\clopath2010 rev-parse HEAD
 git -C references\graupner2012 rev-parse HEAD
python -m pip freeze > environment_initial.txt
```
If conda solving stalls, do not update base; use an existing compatible Python environment or an isolated venv. Keep downloaded sources in references/ outside any public distribution. No original reference model has been executed in this audit.

## Outstanding inputs
Current released AP and synaptic integrator source, archived tests and version hashes are required for A04. Exact source-level parameters and licenses still need review after download. Branch B estimates: 23–44 active hours provisionally, to revise after A.
