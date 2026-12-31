# Post 2 (Depth Vision) — Draft Review and Manifest

Status of everything here: **DRAFT, internal review only.** Nothing has been approved by the author, reviewed by an independent physicist, or validated against the Medium importer.

## Files

| File | Status | Notes |
|---|---|---|
| post2_article.md | Draft; preflight subset passed | 2,600 words approx. incl. captions and references. 23 display blocks rasterized with Matplotlib 3.10.9 (`preflight.py --template`). Not tested against the real importer. |
| F01_two-filters.py / .png | Executed; rendered and inspected (lobes, revised) | Paraxial derivation in the script docstring: lobe |Kz − Kx xE/L| ≤ |Kx| a/L, pinched at Kx = 0. Non-overlap exact for D > 2a. Plot widths exaggerated ×8, stated in caption. Infinite-extent limit only. |
| F02_volume-to-surface.py / .png | Executed; rendered and inspected (4-column layout, revised) | Object, Fourier plane and eye images. Eye values are normalized shares of axial power: 1.00/0.00, 0.89/0.11, 0.50/0.50. Viewing tilt exaggerated (tan θ = 0.35). Passbands drawn as idealized lines, not lobes, pending the lobe derivation. |
| F03_depth-from-phase.py / .png | Executed; rendered and inspected | Exact shift 4.53 mm vs approximation 4.88 mm (7.5 % high at z0 = 30 mm). |
| F04_wallpaper.py / .png | Executed; checked (revised) | Now a periodic disk-and-diamond motif on a 20 mm tile, not random dots. Horizontal period verified as 20 mm. Depth: relaxed viewing +178 mm (behind); converged viewing −94 mm (in front). Perceived depth NOT tested by eye. |
| F05_mountain-autostereogram.py / .png | Executed | Generated at 10 px/mm, 160 × 100 mm pattern plus 10 mm fixation header. Stereo perception NOT tested. |
| F05b_depth-map-reveal.py (produced by F05) / .png | Executed; inspected | Contours at −5, −15, −25, −35 mm. |
| F05_reconstruction-check.png | Executed; inspected | Supplementary. Independent recovery from the dots alone. Peak 16.60 mm recovered vs 16.63 mm generated; median absolute error 0.066 mm over the valid region (62 % of pixels, NCC > 0.5). |
| feature_sheet.py / feature.png | Executed; inspected | Illustrative dark-field render. Not a data figure. |

Figure filenames follow the F-numbered convention in `04_ILLUSTRATIONS.md`, not `figure_01.png` from the template. Rename in the article if the importer requires the template names.

## Verification performed

- Executed all scripts with numpy 2.2.6 and matplotlib 3.10.9. scipy and PyVista are not installed in this environment; the scripts use numpy and matplotlib only. PyVista was not used, although `04_ILLUSTRATIONS.md` prefers it for 3D optical geometry. The only 3D figure is the feature image.
- Checked by hand: tan θ = D/(2L) = 0.08125; background separation 20.00 mm at z = 177.8 mm; relief −40 mm gives 16.7 mm separation; relief 30–40 mm gives 21–29 arcmin of relative disparity.
- The Gaussian-envelope spectra in F02 and the A + B spacing both follow the derivations in the article.
- Rendered and read back F01, F02, F03, F05b, F05 reconstruction and the feature image.

## Findings

**Blocker (must resolve before publication, not before the draft is shared)**
1. No human observer has tested the wallpaper or the mountain. The numerical reconstruction confirms the construction only. The article says so.
2. Post 1 (PSF, OTF, missing cone) is not in the project folder, so the callbacks to it, and its link, are unverified. The Post 1 summary in Section 1 is written from your description and has not been checked against the article.
3. The references are unverified. DOIs are marked "to verify". The title and venue of Tyler and Clarke (1990) need checking against the original; my recollection differs from the outline.

**Major (author decisions or known risks)**
4. Hero image. The outline used the mountain autostereogram as the hero. `04_ILLUSTRATIONS.md` requires the feature image to be distinct from computed figures, so the draft uses a separate dark render. Confirm this change.
5. Viewing scale. The experiments depend on a physical 20 mm reference. Phone and web display sizes vary, and the article gives no reliable way to calibrate them. This needs a solution before publication, for example a fixed-size embed or an on-page scale bar.
6. The claim that Ohzawa, DeAngelis and Freeman show multiplication-like binocular combination is stated from memory and needs checking against the paper.
7. Figure 2's acceptance windows are illustrative. The numbers are relative. The caption says so, but the article should not quote absolute fractions.
8. Gate A (narrative and figure approval) was not formally run. You asked for a draft, so I drafted without it. Treat this as provisional until you approve the beats.

**Minor**
9. Spelling standardized to American, to match the outline ("neighboring").
10. The outline's lowercase section headings were changed to Title Case, as `05_PUBLISHING_CONTRACT.md` requires.
11. The series name "Depth Vision" is my assumption. Confirm the series name and the post number.
12. The closing line repeats the subtitle as a deliberate callback. Keep or cut.
13. The phrase "Our eyes have not been fooled. Our interpretation has" is the outline's. It is a strong claim; the physics supports it, but it should be your call.

**Optional**
14. F05_reconstruction-check.png is not in the article. It could go in a companion post or behind a link.
15. A PyVista version of F03 or the feature image would follow the house preference more closely.

## Preflight and format checks not yet done

- The actual Medium/Windows uploader validator has not been run. `preflight.py` checks a subset only.
- Title Case and sentence case: checked by eye. Headings are Title Case; the subtitle is sentence case.
- Inline math: Unicode with italic variables. Subscripts that Unicode cannot express (K_z, σ_z) appear only in display blocks.
- Metadata: SEO, preview and excerpt fields are blank placeholders for you to complete.
