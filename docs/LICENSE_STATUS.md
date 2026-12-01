# Licensing and provenance gate — pending

**Do not treat this file as a license grant.** This candidate is prepared for private testing. The project intends non-commercial academic and educational distribution; final rights-holder approval is required.

## Proposed approach

For independently authored software, consider the [PolyForm Noncommercial License 1.0.0](https://polyformproject.org/licenses/noncommercial/1.0.0), which explicitly permits use by educational and public research institutions, including funded work. It is source-available rather than OSI open source. For original documentation and artwork, a separate CC BY-NC 4.0 license is an option if the rights holder agrees. Confirm institutional ownership and any grant or collaboration obligations. Do not apply a blanket NC license to third-party material.

## Reference implementations checked on 2026-12-01

| Source | Finding | Action before publication |
|---|---|---|
| [Graupner calcium-based plasticity repository](https://github.com/mgraupe/CalciumBasedPlasticityModel) | README explicitly states GPLv3. | Do not redistribute GPL source or derivative implementations under an incompatible NC license. Confirm independent implementation/provenance of mathematical equations, fitted parameters and any reference-derived materials; obtain permission or use compatible terms if necessary. |
| [Clopath ModelDB 144566](https://github.com/ModelDBRepository/144566) | No explicit license identified in visible repository root/README. | Check file-level notices and provenance of the recurrence/validation data. Obtain permission for any copied code or copyrightable materials. |
| [Pospischil ModelDB 123623](https://github.com/ModelDBRepository/123623) | No explicit license established from inspected original repository README. | Confirm historical educational AP implementation provenance, including whether any code was copied, and permissions for any third-party contributions. |
| User-supplied SVG `1st_model_b.svg` | Supplied directly by project developer; modified vector retained. | Confirm authorship and rights to any underlying morphology/image elements. |

No upstream repositories, MATLAB/NEURON reference scripts or GPL Python package are deliberately bundled here. The included JS numerical files were developed in earlier checkpoints and identified as independent implementations in project records; that assertion is not a legal clearance or a complete source-to-source comparison. Scientific curve data and fixture values originate from documented model reconstructions; check any reference-derived data rights independently. Final distribution remains blocked on these checks. If approved, add the official license text, rights-holder notice, and any required third-party notices to the public repository and HTML; do not modify the license text itself.

## STDP repository deployment decision

The existing neuronal-action-potential and synaptic-integration repositories apply PolyForm Noncommercial 1.0.0 to original code and CC BY-NC-SA 4.0 to original documentation/art. Third-party components retain their own licenses (including BioDraws CC BY-SA 4.0). Their earlier MIT/CC BY-SA grants remain valid for previously released material. See https://github.com/JRamirez-F/neuronal-action-potential/blob/main/LICENSE and https://github.com/JRamirez-F/synaptic-integration/blob/main/LICENSE.

If source provenance and rights are confirmed, the same PolyForm/CC BY-NC-SA split is consistent for independently written STDP material. If STDP contains a derivative of GPLv3 software, use GPLv3-compatible terms for the combined code and do not impose an NC restriction on that covered work; use the complete corresponding source and preserve upstream notices. No-license reference files require permission for redistribution if copied or translated; GPL cannot cure an absent grant. Check the original AP implementation and any reused art/fixtures. If these conditions cannot be established, retain private staging.

No license is applied by this ZIP. Once approval is obtained, add the final LICENSE, LICENSE-CONTENT.md and component notices, update the README and HTML licensing notes, rebuild and regenerate SHA256SUMS.txt. Do not change the existing repositories' licenses.
