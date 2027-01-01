# Optical Sectioning Outline v5 (Draft for Gate A discussion)

**Status:** Outline revision, not reviewed by a second reader. The example numbers have been checked numerically (see Parameters) and match the finished figures.
**Target:** 2,100 words, one feature image, four explanatory figures (Figure 2 = animated GIF plus final still), plus one table rendered as PNG (Section 7).
**Standalone rule:** No reference to the previous post. Define every term the first time it appears.

---

## Story arc

| Beat | Story | Section |
|---|---|---|
| Once upon a time | We had the widefield microscope. It shows living cells, but blurs every depth together. | 1 |
| Every day | To see in 3D, we had to cut the sample into thin slices and image them one by one. | 1, with the reason in 2 |
| One day | We realised that multiplying two PSFs overlaps their OTFs, and that the overlap fills the missing cone. | 3 |
| Because of that | A confocal microscope can section with light: illumination × pinhole detection. | 4 |
| Because of that | The molecule can do the multiplying instead: two-photon excitation, a nonlinear optical effect. The longer wavelength cancels the gain in fine detail; the gain in depth stays. | 5 |
| But | Both must scan a spot, point by point. | End of 5 |
| Until finally | We multiplied the object itself by a striped pattern, and a camera could record the whole field at once. | 6 |
| Ever since | We can image samples in 3D without slicing them, even living cells. | 7 |

**The thread is multiplication, not nonlinearity.** Confocal is linear in light intensity, and so is structured illumination; only two-photon is nonlinear. What gets multiplied changes each time: two PSFs in confocal and two-photon, object and pattern in structured illumination.

**The arc follows the ideas, not the dates.** "One day" is the reader's moment of insight. Do not write it as a historical claim that the OTF argument came first and the confocal microscope followed.

---

## Core insight (the centrepiece)

Section 3 carries the article. The reader should leave with one picture: **keep one optical transfer function (OTF) fixed and slide a second across it. The weighted overlap at each shift is the value of a new OTF at that one frequency. Sweeping through all shifts builds a larger OTF, containing frequencies neither original contained.**

Confocal, two-photon, and structured illumination are three physical ways to produce that overlap. They are implementations. Confocal and two-photon share one argument: each squares the point spread function (PSF), and squaring a PSF is the same as overlapping its OTF with itself. They should be brief and should point back to Figure 2 rather than repeat the construction.

---

## Parameters (fixed for every figure)

| Quantity | Value | Note |
|---|---|---|
| Vacuum wavelength λ | 500 nm | Same for all single-wavelength figures |
| Numerical aperture NA | 1.2 (water immersion) | Realistic high-NA objective |
| Immersion index n | 1.33 | Water |
| Lateral OTF cutoff 2NA/λ | 4.8 µm⁻¹ | Cycles per µm |
| Axial OTF limit (ideal widefield) | ±1.51 µm⁻¹ | (n − √(n² − NA²))/λ, reached at lateral frequency 2.4 µm⁻¹; full width 3.03 µm⁻¹ |
| Object frequency K_obj | (0, 1.2) µm⁻¹ | Purely axial; axial period 0.83 µm; lies in the missing cone |
| Illumination component K_illum | (3.0, 0.6) µm⁻¹ | Chosen so its axial part is half of K_obj |
| Accessed detection frequency K_det | (−3.0, 0.6) µm⁻¹ | K_obj = K_illum + K_det, so sum = (0, 1.2) ✓ |
| Object frequency in Section 6 | (0.8, 1.2) µm⁻¹ | Diagonal; also in the missing cone (the OTF reaches only 0.98 axially at lateral 0.8) |
| Stripe frequency in Section 6, K_illum | (2.4, 0) µm⁻¹ | Purely transverse; half the lateral cutoff, where the OTF is tallest |
| Two-photon excitation wavelength (Section 5) | 800 nm | Two photons carry the energy of one 400 nm photon, so blue emission is possible. The fair one-photon comparison is therefore 400 nm, not 500 nm |

**Why an equal axial split:** it makes the two accessed frequencies symmetric, which is what makes the Figure 2 geometry readable.

**Why K_obj = (0, 1.2):** it lies within reach of all three techniques. An axial frequency of 2.0 would be out of reach for structured illumination with a transverse pattern (limit 1.51) and for two-photon at 800 nm (limit 1.89).

**Why Section 6 uses a diagonal object:** it shows that the method is not limited to flat layers. The layers from Section 2 work with the same stripes: (0, 1.2) moves to (±2.4, 1.2), which is inside the OTF.

**Numerical check (done, from the 3D cap geometry):**

| Case | Requirement | Result |
|---|---|---|
| Confocal, 500 nm | (±3.0, 0.6) inside both OTFs | ✓ Axial limit at lateral 3.0 is 1.44 |
| Two-photon, 800 nm | A pair such as (±1.5, 0.6) inside the 800 nm OTF | ✓ Lateral values from 0.49 to 2.51 work |
| Structured illumination | (3.2, 1.2) and (−1.6, 1.2) inside the detection OTF | ✓ Axial limit at both is 1.39 |

**Approximation label:** Unless marked 800 nm, figures use matched, idealised excitation and emission lobes at 500 nm. Say so in the caption. Real excitation and emission differ.

---

## 1. Looking inside a cell (≈200 words)

- Goal: see the three-dimensional internal structure of a living cell.
- Fluorescence microscopy makes selected structures visible.
- **Once upon a time:** the widefield microscope lights up the whole sample. Changing the focal plane does not isolate a plane: out-of-focus fluorescence still reaches the detector.
- **Every day:** to see in 3D, people cut the sample into thin slices, imaged each one, and stacked the images. Name the cost: a sliced cell is no longer a living cell.
- Pose the question: can the microscope itself be redesigned to slice optically?
- Define the reader's needed concepts inline: spatial frequency, OTF (one sentence each).

**Key message:** Focusing on a depth is not the same as imaging only that depth.

**Transition:** Why can't the microscope simply focus on one slice? The answer lies in what a lens can and cannot transfer.

---

## 2. A lens with a blind spot (≈300 words)

- A lens acts as a filter on spatial frequencies. Its OTF is the set of frequencies it transfers.
- Two points in the aperture, k₁ and k₂, transfer the frequency K = k₁ − k₂. Sweeping over all pairs gives the full OTF. Keep this as prose plus a single equation. **No figure shows it, so the words must carry it:** light from two points in the aperture crosses in the sample and makes stripes; the further apart the points, the finer the stripes.
- The 3D OTF has a **missing cone**: no pair of distinct aperture points gives a purely axial frequency, because two different points always differ sideways.
- There are two ways to be missed: a pattern can be too fine (beyond the lateral cutoff), or it can change only along the axis (in the missing cone). The second is the blind spot this article is about.
- Example: alternating homogeneous fluorescent layers look featureless in an ideal widefield image, because a laterally uniform sheet gives the same integrated signal at any focus.

**Figure 1 — The missing cone**

![](Figure_1.png)

- **Top row, three patterns** (z vertical, x horizontal): flat layers at (0, 1.2), tilted stripes at (3.0, 0.6), and finer stripes with the same tilt at (6.0, 1.2) µm⁻¹.
- **Bottom, the lens's OTF:** an arrow takes each pattern to its point. The layers land in the hatched missing cone ("missed"), the tilted stripes inside a lobe ("transferred"), and the finer stripes beyond the 4.8 µm⁻¹ cutoff ("too fine").
- **Role:** the layers become the running example in Figure 2. The tilted stripes are the illumination part used there.
- **Caption:** **Figure 1. The missing cone.** Three patterns and where each one falls in the lens's OTF. Layers that change only along the optical axis, at (0, 1.2) µm⁻¹, fall in the missing cone and are not transferred. Tilted stripes at (3.0, 0.6) µm⁻¹ are transferred. Stripes with the same tilt but twice as fine, at (6.0, 1.2) µm⁻¹, lie beyond the lateral limit of 4.8 µm⁻¹. Idealised lens, 500 nm, NA 1.2, water; cross-sections with the optical axis z vertical and the lateral direction x horizontal.
- **Alt text:** Top: horizontal layers, tilted stripes, and finer stripes with the same tilt. Arrows lead from each to a point on a two-lobed OTF below: the layers land in the hatched gap between the lobes, the tilted stripes inside the right lobe, and the finer stripes outside it to the right.

**Key message:** The blind spot is a property of conventional widefield imaging, not a defect of the lens.

**Transition:** One lens cannot see the layers. What if we use the lens twice?

---

## 3. Two OTFs overlap to make a new one (≈600 words — centrepiece)

- **One day:** this section is the turning point of the story. Let the reader feel the discovery before naming it.

### Reverse the lens
- The same lens illuminates the sample. Its aperture points produce interference patterns at frequencies given by differences of illumination wavevectors.
- This gives an **illumination OTF**, with the same support as the detection OTF.
- Introduce both as the two frequency maps used throughout.

### Start from the object frequency
- Take K_obj = (0, 1.2) µm⁻¹. Uniform illumination cannot transfer it: it lies in the missing cone.
- Split it into two tilted parts: K_illum = (3.0, 0.6) from the illumination and K_det = (−3.0, 0.6) from the detection.
- Each part lies inside its own OTF, and together they add up to (0, 1.2). Neither optical response alone contains it.

### The geometric construction (the core of the article)
- For a given object frequency, displace a copy of the illumination OTF by that frequency.
- Overlap it with the unshifted detection OTF.
- Every overlap point is one accessible pair (illumination, detection) whose sum equals the object frequency.
- No overlap = not accessible. Overlap = accessible.
- Repeat for all object frequencies: the missing cone fills in.
- **Only now** introduce the term *convolution*: the quantitative version weights each overlap by transfer strength and sums. The figure shows the support; the weighted sum gives the final OTF. State this is three-dimensional; the figure shows a cross-section.
- **The same step seen in space (one sentence, needed by Sections 4 and 5):** multiplying two PSFs at every point in space is the same as overlapping their OTFs in this way. Define the PSF here: the blurred spot a single point produces.
- Avoid Fourier-transform formalism; state this equivalence as a fact.
- Caveat to state in prose: this predicts which frequencies *can* be recovered. A fixed illumination pattern alone only moves frequencies onto the camera; recovery needs an implementation (Sections 4–6).

**Figure 2 — Two OTFs overlap to form an effective OTF** (GIF and still share one figure number)

![](Figure_2.gif)

![[Figure_2_still.png]]

- **GIF, two stacked panels on the same axes** (23 s loop):
  - Top: the detection OTF (blue) stays fixed, the illumination OTF (orange) slides by K, and the overlap is green.
  - Bottom: the new OTF fills in one value per shift.
- **Sequence:** the two OTFs start on top of each other; the shift moves up the axis and pauses at K = (0, 1.2), where arrows show (−3.0, 0.6) + (3.0, 0.6) = (0, 1.2); then all other shifts are swept.
- **Final still:** one original OTF above, the finished new OTF below with the original outlined inside it. No missing cone remains.
- **Number to quote:** at (0, 1.2) the new OTF has about 31% of its peak value.
- **Wording:** the new OTF reaches twice as far, but very weakly near its edge (the colours use a log scale). Avoid an unqualified "doubles the resolution".
- **Caption:** **Figure 2. Two OTFs overlap to make a new one.** The illumination OTF slides across the fixed detection OTF. At each shift K, the weighted overlap gives the value of the new OTF at that one frequency. The layers at (0, 1.2) µm⁻¹, missed by either OTF alone, are now transferred. Idealised matched lobes, 500 nm, NA 1.2, water; cross-section, with the overlap weighted and summed in 3D; logarithmic colour scale.
- **Alt text:** Top: a two-lobed blue OTF stays fixed while an orange copy slides over it, with the overlap in green. Bottom: a larger green OTF fills in step by step, until it covers the gap between the original lobes and reaches twice as far in both directions.

**Key message:** Combining what illumination and detection each transfer gives access to frequencies neither could reach alone. The missing cone is a limit of one OTF, not of the lens.

**Transition:** The overlap tells us which frequencies are useful. Because of that, we can build a microscope that measures them. How?

---

## 4. Confocal: a pinhole makes the overlap physical (≈250 words)

- **Because of that (1):** the overlap can be built in hardware. Replace uniform illumination with a focused spot. Add a detection pinhole conjugate to the focus.
- By reciprocity, a small pinhole gives detection sensitivity set by the detection PSF.
- Fluorescence counts only if the molecule is excited **and** its emission passes the pinhole. Effective response: h_conf(r) = h_ill(r) · h_det(r). With matched PSFs this is h²: confocal **squares the PSF**.
- A product of PSFs is an overlap of OTFs (Section 3), so this is Figure 2 in hardware.
- Pinhole size, for reference: one Airy unit is the Airy-disc *diameter*, 1.22λ/NA ≈ 0.51 µm in the sample at 500 nm and NA 1.2 (the radius is 0.25 µm).
- Caveat to state: the exact product h_ill · h_det holds only for a pinhole much smaller than one Airy unit. A practical pinhole near one Airy unit collects more light and only approximates it.
- Scan illumination and detection together. Assign each detected signal to its scan position. The image shows the object, not sidebands.
- Out-of-focus sheet: light is spread over a larger area and is rejected by the pinhole, giving a peaked axial response.
- Linear in fluorophore density in the normal unsaturated regime.
- Refer to Figure 2 for the frequency construction; do not repeat it.

**Key message:** Confocal squares the response with a pinhole: illumination and detection must agree on the same point.

**Transition:** Could we stop out-of-focus fluorescence from being generated at all?

---

## 5. Two-photon: the molecule does the squaring (≈250 words)

- Open from Section 4: confocal gets the squared PSF from two separate factors, excitation and the pinhole. **Because of that (2),** anything else that multiplies can do the same job, including a nonlinear optical effect in the molecule.
- The molecule must absorb two photons at nearly the same instant. The chance of each scales with the local intensity, h_ill, so the excitation scales with h_ill · h_ill = **h_ill²** (unsaturated regime).
- Put the two side by side. **The text must carry this comparison**, because Figure 3 shows only the two-photon half:
  - Confocal: h_ill · h_det ≈ h²
  - Two-photon: h_ill · h_ill = h_ill²
- Same square, so the same overlap as Figure 2: here the illumination OTF overlaps with a copy of itself. Do not repeat the construction.
- What this means in the sample: out-of-focus fluorescence is barely generated. Add up the light over a whole plane: the sum of I is the same at every depth, but the sum of I² peaks at the focus (Figure 3, right).
- No small pinhole needed: scan the focus and collect all the fluorescence.
- **What squaring buys is depth (the point of this section):**
  - *Gain:* squaring doubles the reach of the OTF and fills the missing cone.
  - *Loss:* two-photon needs twice the wavelength, which halves the reach again.
  - *Net:* the reach is back where it started, but the missing cone stays filled. **We gain sectioning, not finer detail.**
- Name the comparison: this is two-photon at 800 nm against ordinary one-photon widefield at 400 nm, the same energy per excitation. Both OTFs end at the same limits; only the two-photon one has no gap. Keep the lateral numbers out of the text.
- Why accept the longer wavelength: near-infrared light scatters less, so it reaches deeper into tissue. That is a second gain in depth.
- The layers at (0, 1.2) now come through: the two-photon axial limit is 1.89 µm⁻¹. They are weaker than in the ideal confocal case (about 7% of peak, against about 31%).
- The nonlinearity is in excitation intensity, not in fluorophore density. It is special to two-photon: confocal gets its square with ordinary linear fluorescence.

**Figure 3 — Two photons in, one photon out**

![[Figure_3.png]]

- **Left, energy levels:** two red photons lift the molecule from the ground state through a virtual level to the excited state. It loses a little energy, then emits one blue photon.
- **Right, signal against distance from focus:** ∬ I dx dy is flat (one-photon); ∬ I² dx dy peaks at the focus (two-photon), about 0.7 µm wide at half height.
- **For the text:** the integral runs over the whole plane, x and y. Along x alone it would not be flat.
- **Photon colours:** 800 nm is near-infrared and is drawn red. Two such photons carry the energy of one 400 nm photon, so blue emission fits.
- **Caption:** **Figure 3. Two-photon excitation: the molecule does the squaring.** Left: a molecule absorbs two red photons at nearly the same instant, loses a little energy, and emits one blue photon. Right: the excitation light I, summed over the whole plane at depth z, is the same at every depth, so one-photon fluorescence cannot tell where the focus is. The sum of I² peaks at the focus. The gain is in depth: laterally, the longer wavelength largely offsets what the squaring gains. Calculated for an ideal focus at 800 nm (near-infrared, drawn red), NA 1.2, water. Energy levels are schematic.
- **Alt text:** Left: an energy-level diagram with two stacked red arrows up through a virtual level and one blue arrow down. Right: a graph against distance from focus, with a flat line for the integral of I and a narrow peak at zero for the integral of I squared.

**Key message:** Confocal squares the response with a pinhole. Two-photon lets the molecule do the squaring, and the gain is depth.

**Transition:** But both must scan a spot, point by point. Can a camera record the mixed signal in a few exposures?

---

## 6. Structured illumination: a camera records the overlap (≈350 words)

- **Until finally:** instead of multiplying two PSFs, multiply the *object* by a striped light pattern, across the whole field at once.
- Object: diagonal stripes, 1 + a cos(K_obj·r), with K_obj = (0.8, 1.2) µm⁻¹. It lies in the missing cone, so a widefield image shows nothing.
- Illumination: vertical stripes, 1 + b cos(K_illum·r + φ), with K_illum = (2.4, 0) µm⁻¹.
- Product identity (introduced here, one line, no derivation): cos α cos β = ½[cos(α + β) + cos(α − β)].
- So the fluorescence contains two shifted copies of the object: K_obj + K_illum = (3.2, 1.2) and K_obj − K_illum = (−1.6, 1.2). Both lie inside the detection OTF, so the camera can record them.
- **Put the object back together:** take three exposures with the stripes at phases 0, 2π/3, 4π/3. Multiply each image by its own stripes, which moves both copies back to K_obj. Add the three products: the leftover stripe terms cancel, and the object remains on a constant background.
- Multiplying first is essential. Adding the three raw images only gives back the widefield image.
- **Why the result is a section (words only, no figure shows it):** the pattern in the sample does not fade with depth, but its *image* does. Stripes on an in-focus layer reach the camera; stripes on an out-of-focus layer are blurred away. Only light that still carries stripes survives the multiply-and-add step.
- **Precision for real samples:** multiply by the varying part of the stripes only, without their constant level. The constant level would add the widefield image, and its blur, back in. In Figure 4 this makes no difference beyond the constant background, because widefield cannot see that object at all.
- Advantage: one section from three exposures, not a point scan. A volume still needs several depths.
- Limit to name: a purely transverse pattern adds no axial frequency of its own, so the axial reach stays at the detection limit of 1.51 µm⁻¹, against 3.03 for ideal confocal.
- Brief mention: 3D super-resolution SIM uses more illumination components and reconstruction to extend the frequency range. Do not explain it.

**Figure 4 — Bringing a hidden object into view**

![[Figure_4.png]]

- **Top, in the sample:** diagonal object × striped illumination = fluorescence, a slanted grid of spots.
- **Middle, on the OTF:** K_obj (0.8, 1.2) is outside. Arrows of length K_illum move it right to (3.2, 1.2) and left to (−1.6, 1.2), both inside.
- **Bottom, reconstruction:** three rows, one per stripe position, each showing camera image × its own stripes = product. The three products add up to the original object.
- **For the text:** the panels are x–z cross-sections, so each "camera image" is a slice through a stack taken at many focus depths, not a single photo.
- **Caption:** **Figure 4. Structured illumination brings a hidden object into view.** Top: a diagonal object multiplied by striped illumination. Middle: the object frequency K_obj = (0.8, 1.2) µm⁻¹ lies outside the detection OTF. Stripes at K_illum = (2.4, 0) µm⁻¹ create copies at K_obj + K_illum and K_obj − K_illum, and both lie inside. Bottom: the stripes are placed at three positions. Each camera image is multiplied by its own stripe pattern, which moves both copies back to K_obj, and the three products are added. Everything else cancels to a constant background, leaving the object. Simulated without noise, 500 nm, NA 1.2, water; cross-sections through a focus stack, optical axis vertical; background level reduced and contrast stretched for display; mirror-image frequencies not drawn.
- **Alt text:** Top: diagonal stripes times vertical stripes gives a slanted grid of spots. Middle: a two-lobed OTF with the object frequency in the gap between the lobes and arrows moving it left and right to a point inside each lobe. Bottom: three rows, each a camera image times its own stripe pattern giving a product; the three products add up to the original diagonal stripes.

**Key message:** Stripes carry hidden depth information into the camera's view. Multiplying by the same stripes brings it back, with no point scanning.

**Transition:** Three instruments, one idea. What has it changed?

---

## 7. Slicing with light (≈150 words)

- **Ever since:** return to the opening question. We can image samples in 3D without slicing them, and because nothing is cut, the cell can stay alive.
- Summary of the three implementations of one principle. **Rendered as a PNG table image**, with its own caption, alt text, and source (not a Markdown table):

  | Technique | Overlap realised by | Readout |
  |---|---|---|
  | Confocal | Illumination × detection sensitivity (pinhole) | Matched spot scanning |
  | Two-photon | Illumination × illumination (molecule) | Focus scanning |
  | Structured illumination | Object × selected illumination pattern | Phase-shifted camera exposures |

![[Table.png]]

- **Caption:** **Table. Three ways to make the overlap.** Three different hardware routes, one frequency-mixing principle. Source: author's own summary.
- **Alt text:** Confocal: illumination times detection sensitivity, set by the pinhole, read out by matched spot scanning. Two-photon: illumination times illumination, set by the molecule, read out by focus scanning. Structured illumination: object times one selected illumination pattern, read out by phase-shifted camera exposures.

- Closing: when nature does not supply the frequencies we need, the instrument can supply them.

**Key message:** Three different hardware routes, one principle: multiply, and the missing cone fills in.

---

## Figure plan (summary)

| Figure | Section | Content | Name in this outline | Project file |
|---|---|---|---|---|
| Feature image | Opening | 3D fluorescent cell with optical section; no equations or schematics | To do | To do |
| 1 | 2 | Three patterns and where each falls on the OTF | `Figure_1.png` | `figures/figure1_missing_cone.png` |
| 2 | 3 | Overlapping OTFs → new OTF | `Figure_2.gif`, `Figure_2_still.png` | `figure2/figure2_overlapping_otfs.gif`, `figure2/figure2_final_still.png` |
| 3 | 5 | Energy levels; ∬ I flat, ∬ I² peaked | `Figure_3.png` | `figures/figure3_two_photon.png` |
| 4 | 6 | Object × stripes, shift into the OTF, rebuild from three exposures | `Figure_4.png` | `figures/figure4_diagonal_object.png` |
| Table image | 7 | Three-technique summary | `Table.png` | `figures/table_three_techniques.png` |

**Count note:** Four explanatory figures, as the brief asks. The Section 7 PNG is counted as a table, not a fifth figure.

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

1. Verify references 1 to 4 and the four gap candidates.
2. Decide the feature image source.
3. Confirm the 500 nm idealisation is acceptable for Figure 2 with the approximation label.