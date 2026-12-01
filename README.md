# Ephys Research Lab — Associative Synaptic Plasticity

**Version 1.0.0 release candidate 1 — frozen implementation SP-A09.9**  
**Status: private staging candidate; public redistribution approval pending.**

An interactive current-clamp research and teaching workstation for exploring timing-, frequency-, burst- and profile-dependent plasticity with two independently stimulated afferent pathways. Intended for researchers and advanced students. The illustrated CA1 morphology is not a compartmental model. The numerical neuron is a generic Pospischil-based regular-spiking point neuron.

## Run

Open `index.html` in a recent desktop Chrome or Edge. It contains the complete application, original vector-derived artwork and Blob workers. No installation, Python, NEURON, account or external data service is required. References link to external websites. Use a fresh matched run or Replay for exact comparison with mapping conditions; ordinary queued protocols retain preparation history. Export results before resetting or closing the page.

## Included

- Graupner–Brunel calcium-based plasticity (corrected 2012 parameters), Clopath voltage-based educational coupling and a fixed-strength control.
- Dual afferent pathways, independently configurable stimulation, current injection and measured EPSPs.
- Live 40 s recording, time navigation, synchronized dual cursors and effective calcium for GB.
- Comparative single/doublet STDP mapping across GB profiles, repeat/seed control, exact replay, JSON and EPSP CSV exports.
- Scientific documentation, source files, exact parameter fixture and archived validation results.

## Quick reference experiment

Use the classical pre–post LTP template, hippocampal cultures, seed 20261205, 60 pairings at 1 Hz, command lag +10 ms, 2500 pA/1 ms, both baseline conductances 2 nS. Choose Fresh matched run and Maximum time scale. Expected EPSP A ~121.3058%, B ~99.8182% (100% = measured baseline). For a mapping comparison use the same profile/seed and one lag. More reference results: `docs/RELEASE_AUDIT.md`.

## Rebuild and validation

From `src/`, run `python build_live.py` (Python standard library only). Output: `Ephys_Synaptic_Plasticity_SP_A09_9.html`. This must match `index.html` by SHA-256 after rebuilding the release-branded source. `make_art.py` is optional and requires lxml; original and processed SVG are supplied. The HTML has no runtime package dependencies. For test scripts, copy `validation/test_release_full.py`, `validation/test_release_launch.py` or `validation/test_a099.py` beside the built HTML in `src/`. Tests use Python Playwright, Chromium and Linux executable path `/usr/bin/chromium` (adapt as needed). Recorded results are included. Direct navigation was blocked by the test environment; the main regression used Chromium page content and real Web Workers.

## Deployment (after approval)

Repository name: `STDP` (https://github.com/JRamirez-F/STDP). Create it privately first. Copy the contents of this folder to the repository root. Once public rights and the license are cleared, set GitHub Pages to deploy from `main` / root. Target: https://jramirez-f.github.io/STDP/. A .nojekyll file is included. Test the actual HTTPS URL in Chrome and Edge, confirm workers and exports, then add a card to the website and tag `v1.0.0`. Do not commit the ZIP itself or downloaded upstream reference repositories. The HTML now displays v1.0.0-rc.1 while exported results retain the SP-A09.9 implementation identifier. The runtime equations are unchanged; see validation/release_branding_smoke.json. Do not tag v1.0.0 until the hosted smoke test and license approval are complete. No repository has been created or published by this package.

## Scientific limits

See the in-application scientific notes and `docs/RELEASE_AUDIT.md`. No physical calcium concentration, explicit calcium channels, dendritic integration, stochastic transmitter release, independent bouton dynamics or voltage clamp. The model is not clinically validated. This is a research/teaching tool, not evidence that a specific biological synapse will behave as predicted. Full trace retention stops at 600 s; afterward live mode uses only the recent ~409 ms ring and a long live window will not remain populated. Event/probe/AP archives have separate limits. Exported JSON does not contain the full continuous recording. No persistence of mapping results across page reloads. Long-duration resource performance and a complete closed-loop timestep convergence audit remain open.

## Licensing and citation

See `docs/LICENSE_STATUS.md`. A noncommercial software license is proposed but has not been granted or applied in this candidate. Confirm institutional ownership, original artwork rights and third-party code/data provenance before public redistribution. Cite the original model and protocol papers, the simulator version and exported configuration/seed.
