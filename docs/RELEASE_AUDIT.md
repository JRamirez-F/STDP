# Release audit — SP-A09.9 / 1.0.0-rc.1

Date: 2026-12-01. No runtime edits made during this audit. Acceptance is a numerical/UI regression screen, not proof of biological validity.

## Current execution

- Extracted the SP-A09.9 source package into a new directory and rebuilt it. HTML SHA-256 identical to the supplied standalone artifact.
- Six numerical files (`frozen_engine.js`, `fixture.json`, `live.js`, `mapping.js`, `mapping_worker.js`, `worker_live.js`) are byte-for-byte identical to SP-A09.6.
- Executed full browser regression using Chromium and actual workers, with the new artwork enabled. Two classical 60-pair protocols and two burst protocols (200 detected APs each) passed. Exact cortical and doublet replay and a fresh matched doublet run passed; reported errors were zero for all checked quantities. See `validation/test_release_full_results.json`.
- Clopath and fixed strength manual EPSPs: valid, 4.189127563883915 mV, 100% baseline. No page errors in either test. See `validation/release_launch_tests.json`.
- Direct file and localhost navigation attempted and blocked by administrator policy. Browser tests ran via page content, with real workers. Hosted HTTPS launch/exports still require a test on the actual deployment.
- Previous SP-A09.9 tests verified A/B bouton flashes, AP and cable animation, reset and short exact replay. See archived `validation/test_a099_results.json`. Previous user reported successful local interaction testing; no new user-side tests assumed.

## Full regression expected values

| Profile / protocol | Command lag | A EPSP (% baseline) | APs |
|---|---:|---:|---:|
| Hippocampal cultures, 60 at 1 Hz | +10 ms | 121.30578241659525 | 60/60 |
| Cortical slices, 60 at 1 Hz | +10 ms | 102.84327240227343 | 60/60 |
| Hippocampal slices, 200 single at 5 Hz | +10 ms | 74.72717987978318 | 200/200 |
| Hippocampal slices, 100 doublet at 5 Hz, 11.5 ms command ISI | +10 ms | 139.96854018249152 | 200/200 |

Seed 20261205, fresh matched preparation for these conditions; exact observed timings, comparison pathway, probe values and model settings in validation JSON. Numerical equality is not a claim of quantitative biological accuracy. Full Clopath induction and all arbitrary protocol combinations have not been retested.

## Remaining gates

1. Public licensing and source provenance approval (see LICENSE_STATUS.md).
2. Test local and actual hosted launch, worker execution, exports and user navigation on target browsers.
3. For extended recordings: history cap at 600 s, then approximately 409.6 ms rolling buffer; no full trace export. Separate archive capacity limits 20,000 arrival events, 2,000 measurements and 200,000 AP roots; archive limit can stop simulation. No full 30–60 minute resource benchmark, full streaming Clopath validation or comprehensive closed-loop timestep convergence. These are documented limitations, not completed tests. For this release recommend experiments within the recording cap and fresh preparation resets between independent conditions.
4. Confirm release attribution/copyright and website destination; replace private prototype labels after approval; rerun smoke tests and tag release.

## Deferred work

Inglebert et al. 2020 model reconstruction (extracellular Ca dependence, nonlinear summation, graded efficacy, slope measurement, longer protocols) is a separate numerical branch. Do not retrofit existing profiles. Subsequent branches: dendritic/NMDA plasticity, presynaptic/STP, intrinsic excitability, BTSP, microcircuits.

## Repository staging follow-up

For the STDP repository, the UI title and visible release candidate labels were updated (no change to numerical engine, scheduler, fixture, mapping, recording or artwork files). The new build preserves exported implementation ID SP-A09.9. Chromium branding/manual EPSP smoke passed at 4.189127563883915 mV; a fresh complete 100-doublet protocol yielded 139.96854018249152% with 200 detected APs. A screenshot from that run is included for the lab landing page. Hosted navigation and public licensing remain pending. The initial frozen-build hash statement above refers to the previous unbranded artifact, not this new release-branded HTML.
