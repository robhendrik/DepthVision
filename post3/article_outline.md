# Optical Sectioning Outline v2 (Draft for Gate A discussion)

**Status:** Outline revision, not reviewed by a second reader. Numbers marked *to verify* must be computed in the figure script before drafting.
**Target:** 2,100 words, one feature image, four explanatory figures (Figure 2 = animated GIF plus final still), plus one table rendered as PNG (Section 7).
**Standalone rule:** No reference to the previous post. Define every term the first time it appears.

---

## Core insight (the centrepiece)

Section 3 carries the article. The reader should leave with one picture: **two shifted copies of the optical transfer function (OTF) overlap, and the overlap region is a new, larger OTF that contains frequencies neither original OTF contained.**

Confocal, two-photon, and structured illumination are three physical ways to produce that overlap. They are implementations. They should be brief and should point back to Figure 2 rather than repeat the construction.

---

## Parameters (fixed for every figure)

| Quantity | Value | Note |
|---|---|---|
| Vacuum wavelength λ | 500 nm | Same for all single-wavelength figures |
| Numerical aperture NA | 1.2 (water immersion) | Realistic high-NA objective |
| Immersion index n | 1.33 | Water |
| Lateral OTF cutoff 2NA/λ | ≈ 4.8 µm⁻¹ | Cycles per µm; *to verify* |
| Axial OTF extent (ideal widefield) | ≈ 3.0 µm⁻¹ | 2(n − √(n² − NA²))/λ; *to verify numerically* |
| Object frequency K_obj | (0, 2.0) µm⁻¹ | Purely axial; axial period 0.5 µm; lies in the missing cone |
| Illumination component K_ill | (3.0, 1.0) µm⁻¹ | Chosen so its axial part is half of K_obj |
| Accessed detection frequency K_det | (−3.0, 1.0) µm⁻¹ | K_obj = K_det + K_ill, so sum = (0, 2.0) ✓ |

**Why K_z/2 split:** equal axial share makes the two accessed frequencies symmetric, which is what makes the Figure 2 geometry readable.

**Check required before drafting:** (3.0, 1.0) must lie inside the illumination OTF and (−3.0, 1.0) inside the detection OTF. Both are inside the lateral cutoff of 4.8, but the cap geometry of the 3D support must be checked numerically, not assumed.

**Approximation label:** Figures use matched, idealised excitation and emission lobes at 500 nm. Say so in the caption. Real excitation and emission differ.

---

## 1. Looking inside a cell (≈200 words)

- Goal: see the three-dimensional internal structure of a living cell.
- Fluorescence microscopy makes selected structures visible.
- Changing the focal plane does not isolate a plane: out-of-focus fluorescence still reaches the detector.
- Physically sectioning the sample was the traditional workaround.
- Pose the question: can the microscope itself be redesigned to slice optically?
- Define the reader's needed concepts inline: spatial frequency, OTF (one sentence each).

**Key message:** Focusing on a depth is not the same as imaging only that depth.

---

## 2. A lens with a blind spot (≈300 words)

- A lens acts as a filter on spatial frequencies. Its OTF is the set of frequencies it transfers.
- Two points in the aperture, k₁ and k₂, transfer the frequency K = k₁ − k₂. Sweeping over all pairs gives the full OTF. Keep this as prose plus a single equation.
- The 3D OTF has a **missing cone**: no pair of distinct aperture points gives a purely axial frequency.
- Example: alternating homogeneous fluorescent layers look featureless in an ideal widefield image, because a laterally uniform sheet gives the same integrated signal at any focus.

**Figure 1 — The missing cone**
- Two-point aperture and its tilted sinusoidal pattern.
- Full conventional 3D OTF, cross-section.
- Purely axial object frequency lying inside the missing cone.

**Key message:** The blind spot is a property of conventional widefield imaging, not a defect of the lens.

---

## 3. Two OTFs overlap to make a new one (≈600 words — centrepiece)

### Reverse the lens
- The same lens illuminates the sample. Its aperture points produce interference patterns at frequencies given by differences of illumination wavevectors.
- This gives an **illumination OTF**, with the same support as the detection OTF.
- Introduce both as the two frequency maps used throughout.

### Start from the object frequency
- Take K_obj = (0, 2.0) µm⁻¹. Uniform illumination cannot transfer it.
- Add an illumination component K_ill = (3.0, 1.0) µm⁻¹.
- Product identity (one line, no derivation): cos α cos β = ½[cos(α+β) + cos(α−β)].
- The product yields two frequencies, K_obj + K_ill and K_obj − K_ill. Keep the difference term: K_obj − K_ill = (−3.0, 1.0) µm⁻¹ lies in the detection OTF. Neither optical response alone contains (0, 2.0).

### The geometric construction (the core of the article)
- For a given object frequency, displace a copy of the illumination OTF by that frequency.
- Overlap it with the unshifted detection OTF.
- Every overlap point is one accessible pair (illumination, detection) whose sum equals the object frequency.
- No overlap = not accessible. Overlap = accessible.
- Repeat for all object frequencies: the missing cone fills in.
- **Only now** introduce the term *convolution*: the quantitative version weights each overlap by transfer strength and sums. The figure shows the support; the weighted sum gives the final OTF. State this is three-dimensional; the figure shows a cross-section.
- Avoid Fourier-transform formalism.
- Caveat to state in prose: this predicts which frequencies *can* be recovered. A fixed illumination pattern alone only moves frequencies onto the camera; recovery needs an implementation (Sections 4–6).

**Figure 2 — Two OTFs overlap to form an effective OTF** (GIF and still share one figure number)
- *GIF, two panels, common axes and colour scheme:*
  - Left: fixed detection OTF; illumination OTF translated to the chosen object frequency; overlap highlighted.
  - Right: effective OTF drawn progressively as object frequencies are swept from the origin, through the missing cone, to the cutoff.
- *Final still:* conventional OTFs and completed effective OTF. Optional small confocal-arrangement inset if space permits.
- Caption must state: idealised matched lobes at 500 nm, NA 1.2; cross-section; weighted overlap computed for the final panel.

**Key message:** Combining what illumination and detection each transfer gives access to frequencies neither could reach alone. The missing cone is a limit of one OTF, not of the lens.

**Transition:** The overlap tells us which frequencies are useful. How do we build a microscope that measures them?

---

## 4. Confocal: a pinhole makes the overlap physical (≈250 words)

- Replace uniform illumination with a focused spot. Add a detection pinhole conjugate to the focus.
- By reciprocity, a small pinhole gives detection sensitivity set by the detection PSF.
- Fluorescence counts only if the molecule is excited at the focus **and** its emission passes the pinhole. Effective response: h_conf(r) = h_ill(r) · h_det(r).
- Pinhole size, for reference: about one Airy unit, 0.61λ/NA ≈ 0.25 µm at 500 nm and NA 1.2 (*to verify in script*).
- Scan illumination and detection together. Assign each detected signal to its scan position. The image shows the object, not sidebands.
- Out-of-focus sheet: light is spread over a larger area and is rejected by the pinhole, giving a peaked axial response.
- Linear in fluorophore density in the normal unsaturated regime.
- Refer to Figure 2 for the frequency construction; do not repeat it.

**Key message:** Confocal detection realises the overlap by matching illumination and detection scanning.

**Transition:** Could we stop out-of-focus fluorescence from being generated at all?

---

## 5. Two-photon: the excitation multiplies itself (≈250 words)

- One-photon excitation is linear in intensity. Two-photon excitation is quadratic: R ∝ I² (unsaturated regime).
- Explain why: the two photons must arrive together, so only high local intensity contributes.
- **Correct the mechanism (important):** a single illumination pattern I = 1 + cos(K·r) squared gives only frequencies 0, ±K, ±2K. It does not mix two different frequencies. To obtain an axial component, the pattern needs two tilted components K_a = (3.0, 1.0) and K_b = (−3.0, 1.0). Their sum is (0, 2.0). A pattern with one central and two symmetric off-axis points provides these (*to verify the aperture-point geometry in script*).
- Effective excitation ∝ h_ill²; the overlap argument from Section 3 applies with both OTFs describing intensity.
- No small pinhole needed: scan the focus and collect fluorescence.
- Wavelength: longer excitation (about 1000 nm, twice the emission wavelength) penetrates scattering tissue better. Halving the wavelength doubles the lateral OTF cutoff of the illumination (about 2.4 µm⁻¹ at 1000 nm, NA 1.2, *to verify*). Mention the scaling; do not claim it equals the confocal example.
- Nonlinearity is in excitation intensity, not in fluorophore density.

**Figure 3 — Multiplying illumination by itself**
- Three aperture points and the two tilted intensity components they produce.
- Nonlinear excitation, I², and the axial component that appears.
- Self-overlap of the illumination OTF, in the same visual language as Figure 2.
- Optional inset: total fluorescence versus focus position for linear versus quadratic excitation in a homogeneous sheet.

**Key message:** Two-photon excitation achieves the mixing in the sample's nonlinear response rather than in a detection gate.

**Transition:** Both need point scanning. Can a camera record the mixed signal in one exposure?

---

## 6. Structured illumination: a camera records the overlap (≈350 words)

- Use a single transverse illumination frequency, applied to the whole field at once.
- Object: O(z) = 1 + a cos(K_z z). Illumination: I(x) = 1 + b cos(K_x x + φ).
- Product identity (from Section 3, not re-derived): cos(K_z z) cos(K_x x) = ½[cos(K_x x + K_z z) + cos(K_x x − K_z z)].
- The mixed terms carry the axial information on tilted frequencies (±K_x, ±K_z). Choose K_x so that (K_x, K_z) lies inside the detection OTF (*to verify*).
- **Correct the sectioning mechanism (important):** the depth discrimination comes from the illumination pattern's contrast, which falls off with defocus. A sheet near focus shows strong modulation; a defocused sheet shows weak modulation. The mixed-frequency picture explains *which* information reaches the camera; the defocus dependence explains *why* the result is a section.
- Three camera exposures at phases 0, 2π/3, 4π/3. Demodulate to remove background and illumination stripes; the modulation amplitude gives the optical section.
- Advantage: one section from a few exposures, not a point scan. A volume still needs several depths.
- Single illumination frequency reaches only part of the axial range. Name this limit.
- Brief mention: 3D super-resolution SIM uses more illumination components and reconstruction to extend the frequency range. Do not explain it.

**Figure 4 — Moving information out of the missing cone**
- Purely axial object modulation.
- Transverse structured illumination pattern.
- Mixed fluorescence modulation.
- Frequency diagram: object information shifted into the existing detection OTF.
- Optional inset: three phase-shifted exposures and the extracted section.

**Key message:** Depth information is recovered without point scanning by encoding it in the fluorescence spatial frequencies and demodulating camera images.

---

## 7. Slicing with light (≈150 words)

- Return to the opening question: looking inside a cell without cutting it.
- Summary of the three implementations of one principle. **Rendered as a PNG table image**, with its own caption, alt text, and source (not a Markdown table):

  | Technique | Overlap realised by | Readout |
  |---|---|---|
  | Confocal | Illumination × detection sensitivity | Matched spot scanning |
  | Two-photon | Illumination × illumination (nonlinear) | Focus scanning |
  | Structured illumination | Object × selected illumination pattern | Phase-shifted camera exposures |

- Closing: when nature does not supply the frequencies we need, the instrument can supply them.

**Key message:** Three different hardware routes, one frequency-mixing principle.

---

## Figure plan (summary)

| Figure | Section | Content | Files |
|---|---|---|---|
| Feature image | Opening | 3D fluorescent cell with optical section; no equations or schematics | Single image |
| 1 | 2 | Missing cone: aperture, OTF, axial object | Static |
| 2 | 3 (shared with 4) | Overlapping OTFs → effective OTF | GIF + still |
| 3 | 5 | Three-point illumination, I², self-overlap | Static (+ optional inset) |
| 4 | 6 | Structured illumination shifts information into OTF | Static (+ optional inset) |
| Table image | 7 | Three-technique summary table as PNG | Static PNG |

**Count note:** The brief asks for four explanatory figures. The Section 7 table PNG is a fifth image. Confirm whether it counts toward the four; if it does, one of Figures 1–4 must be dropped or merged, or the Section 7 table reverts to prose.

Calculated figures must be generated by a reproducible Python script; the feature image is separate.

---

## References: status

I could not verify any DOI from this environment: doi.org is not on the network allowlist, so the links could not be fetched. Status below reflects what I could establish, not a check of the sources themselves.

| # | Reference (as in v1) | Status | Action |
|---|---|---|---|
| 1 | Zhang et al. (2025), *Light Sci. Appl.*, DOI 10.1038/s41377-024-01677-x | **Unverified.** Year plausible for a 2024 DOI; confirm year and that it is the main review. | Check the article page; confirm author list and year |
| 2 | Sheppard et al. (2023), *Photonics*, "Background Rejection in Two-Photon Fluorescence Image Scanning Microscopy" | **Unverified, high priority.** The title and claimed relevance (OTF and optical sectioning) need confirming; the paper may cover a different point. | Check that the claim is supported before citing it for the OTF link |
| 3 | Denk, Strickler & Webb (1990), *Science*, "Two-photon laser scanning fluorescence microscopy" | Well-known foundational paper; DOI not checked here. | Confirm DOI |
| 4 | Neil, Juškaitis & Wilson (1997), *Opt. Lett.*, "Method of obtaining optical sectioning by using structured light in a conventional microscope" | Widely cited structured-illumination sectioning paper; DOI not checked here. | Confirm DOI |

### Gaps

- **Missing-cone / 3D OTF definition (Section 2):** no citation. Candidate: Streibl (1985), *JOSA A*, "Three-dimensional imaging by a microscope." *Candidate from memory, not verified.*
- **Confocal theory (Section 4):** no citation. Candidate: Wilson & Sheppard (1984), *Theory and Practice of Scanning Optical Microscopy*. *Candidate from memory, not verified.*
- **Two-photon OTF/wavelength scaling (Section 5):** the claim has no source. Candidate: find a 2P PSF/OTF reference before stating the wavelength scaling.
- **3D SIM mention (Section 6):** candidate: Gustafsson (2008), *PNAS*, "Three-dimensional resolution doubling in wide-field fluorescence microscopy by structured illumination." *Candidate from memory, not verified.*
- **Feature image rights:** source and licence not yet identified.

---

## Open items before Gate A

1. Run the parameter check: confirm (3.0, 1.0) and (−3.0, 1.0) lie inside the NA 1.2 illumination and detection OTFs; confirm the two-photon aperture-point geometry; confirm the axial OTF extent.
2. Verify references 1 to 4 and the four gap candidates.
3. Confirm the figure count, given the Section 7 table PNG (see count note).
4. Decide the feature image source.
5. Confirm the 500 nm idealisation is acceptable for Figure 2 with the approximation label.