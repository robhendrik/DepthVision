# How Microscopes Slice with Light

*One multiplication lets a microscope see depth without cutting the sample.*

Outline v8 (draft for Gate A discussion)

**Status:** Outline revision, not reviewed by a second reader. The example numbers have been checked numerically (see Parameters). The transfer strengths (30% confocal, 8% two-photon) and the 0.7 µm peak width were confirmed by a separate calculation that shares no code with the figure scripts. Captions and alt text use the corrected figure labels.
**Target:** about 2,150 words (Section 6 gets 50 more), one feature image, four explanatory figures (Figure 2 = animated GIF plus final still), plus one table rendered as PNG (Section 7).
**Depth rule:** The topic is depth sensitivity. Make no quantitative statement about lateral resolution in the text, captions, alt text or figures. Lateral frequencies appear only as coordinates, where the depth argument needs them.
**Frequency convention:** all spatial frequencies are in cycles per micrometre, so every sinusoid carries a factor 2π: cos(2πK·r).
**Standalone rule:** No reference to the previous post. Define every term the first time it appears.

---

## Story arc

| Beat | Story | Section |
|---|---|---|
| Once upon a time | We had the widefield microscope. It shows living cells, but blurs every depth together. | 1 |
| Every day | One important way to see depth was to cut the sample into thin slices and image them one by one. | 1, with the reason in 2 |
| One day | We realised that multiplying by a light pattern shifts hidden frequencies to where the lens can see them. Done for all patterns at once, two OTFs overlap and the missing cone fills in. | 3 |
| Because of that | A confocal microscope can section with light: illumination × pinhole detection. | 4 |
| Because of that | The molecule can do the multiplying instead: two-photon excitation, a nonlinear optical effect. The gain is depth. | 5 |
| But | Both must scan a spot, point by point. | End of 5 |
| Until finally | We multiplied the object itself by a striped pattern, and a camera could record the whole field at once. | 6 |
| Ever since | We can image samples in 3D without slicing them, even living cells. | 7 |

**The thread is multiplication, not nonlinearity.** Confocal and structured illumination work with ordinary excitation that is linear in light intensity; only two-photon needs a nonlinear effect. What gets multiplied changes each time: two PSFs in confocal and two-photon, object and pattern in structured illumination.

**The arc follows the ideas, not the dates.** "One day" is the reader's moment of insight. Do not write it as a historical claim that the OTF argument came first and the confocal microscope followed.

---

## Core insight (the centrepiece)

Section 3 carries the article. The reader should leave with one picture: **keep one optical transfer function (OTF) fixed and slide a second across it. Where they overlap, that frequency is accessible. The weighted overlap, summed in 3D, says how strongly it is transferred. Sweeping through all shifts builds a new OTF that transfers frequencies neither original could.**

Confocal, two-photon, and structured illumination are three physical ways to produce that overlap. They are implementations. Confocal and two-photon share one argument: each squares the point spread function (PSF), and squaring a PSF is the same as overlapping its OTF with itself. They should be brief and should point back to Figure 2 rather than repeat the construction.

**Terms to keep apart throughout:**

| Term | Meaning |
|---|---|
| OTF | How strongly each spatial frequency is transferred |
| OTF support | Which frequencies are transferred at all; the shaded shape in Figure 1 |
| Cutoff | Where the support ends in a given direction |
| Resolution | How fine a detail can be distinguished in practice; depends on transfer *strength*, not only on the cutoff |
| Optical sectioning | Rejection of out-of-focus light; depends on whether the missing cone is filled |

---

## Parameters (fixed for every figure)

| Quantity | Value | Note |
|---|---|---|
| Vacuum wavelength λ | 500 nm | Same for all single-wavelength figures |
| Numerical aperture NA | 1.2 (water immersion) | Realistic high-NA objective |
| Immersion index n | 1.33 | Water |
| Lateral OTF cutoff 2NA/λ | 4.8 µm⁻¹ | Cycles per µm. Working value for the figure scripts; do not quote it in the article |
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

**Illumination and detection OTFs:** they are identical only under this idealisation, which assumes the same wavelength and the same pupil for both. In a real microscope the emission wavelength is longer than the one-photon excitation wavelength, so the two differ in size.

**Approximation label:** Unless marked 800 nm, figures use matched, idealised excitation and emission lobes at 500 nm. Say so in the caption. Real excitation and emission differ.


## Feature image
![[Feature.png]]
- Caption: The same focal plane without and with optical sectioning. Left: light from every depth, simulated from the confocal stack. Right: one confocal section. Mouse kidney tissue. Image data: Genevieve Buckley, Monash Micro Imaging (CC0), via scikit-image; recoloured and processed by the author.
- Alt text: Kidney tissue in green, orange and blue. The left half is hazy; across a thin vertical line, the right half shows the tissue sharply against black.
- Source: Image generated by author.

---

## 1. Looking inside a cell (≈200 words)

- Goal: see the three-dimensional internal structure of a living cell.
- Fluorescence microscopy makes selected structures visible.
- **Once upon a time:** the widefield microscope lights up the whole sample. Changing the focal plane does not isolate a plane: out-of-focus fluorescence still reaches the detector.
- **Every day:** an important way to see depth was to cut the sample into thin slices, image each one, and stack the images. Name the cost: a sliced cell is no longer a living cell. It was not the only way: a stack of images taken at different focus positions can also be sharpened by computation (ref. 12). Say so in half a sentence.
- Pose the question: can the microscope itself be redesigned to slice optically?
- Define the reader's needed concepts inline, one sentence each: *spatial frequency* (how many stripes fit in a micrometre, and in which direction) and *OTF* (how strongly the lens transfers each spatial frequency).

**Key message:** Focusing on a depth is not the same as imaging only that depth.

**Transition:** Why can't the microscope simply focus on one slice? The answer lies in what a lens can and cannot transfer.

---

## 2. A lens with a blind spot (≈300 words)

- A lens acts as a filter on spatial frequencies. Its OTF says which frequencies get through **and how strongly**. The region where it is not zero is the *support*.
- **Where the OTF comes from (no figure shows it, so the words must carry it):**
  - Light from *different* fluorescent molecules does not interfere; their images simply add in brightness.
  - Light from *one* molecule passes through every point of the aperture at once, and these parts do interfere when they meet again in the image.
  - Each pair of aperture points, k₁ and k₂, contributes one stripe pattern with frequency K = k₁ − k₂. The further apart the points, the finer the stripes.
  - The more pairs share the same K, the more strongly that frequency is transferred. All pairs together give the full OTF.
  - Keep this as prose plus the single equation.
- The 3D OTF has a **missing cone**: no pair of distinct aperture points gives a purely axial frequency, because two different points always differ sideways.
- There are two ways to be missed: a pattern can be too fine for the lens, or it can change only along the axis (in the missing cone). The second is the blind spot this article is about.
- Example: alternating homogeneous fluorescent layers look featureless in an ideal widefield image, because a laterally uniform sheet gives the same integrated signal at any focus.

**Figure 1 — The missing cone**

![](Figure_1.png)

- **Top row, three patterns** (z vertical, x horizontal): flat layers at (0, 1.2), tilted stripes at (3.0, 0.6), and finer stripes with the same tilt at (6.0, 1.2) µm⁻¹.
- **Bottom, the OTF support:** an arrow takes each pattern to its point. The layers land in the hatched missing cone ("missed"), the tilted stripes inside a lobe ("transferred"), and the finer stripes outside the lobes ("too fine"). The uniform shading shows *which* frequencies are transferred, not how strongly.
- **Role:** the layers become the running example in Figure 2. The tilted stripes are the illumination part used there.
- **Caption:** **Figure 1. The missing cone.** Three patterns and where each one falls relative to the lens's OTF support, the region of frequencies it transfers. The uniform shading does not show transfer strength. Layers that change only along the optical axis, at (0, 1.2) µm⁻¹, fall in the missing cone and are not transferred. Tilted stripes at (3.0, 0.6) µm⁻¹ are transferred. Stripes with the same tilt but twice as fine, at (6.0, 1.2) µm⁻¹, are too fine for the lens. Idealised lens, 500 nm, NA 1.2, water; cross-sections with the optical axis z vertical and the lateral direction x horizontal.
- **Alt text:** Top: horizontal layers, tilted stripes, and finer stripes with the same tilt. Arrows lead from each to a point on a plot of the two-lobed OTF support below: the layers land in the hatched gap between the lobes, the tilted stripes inside the right lobe, and the finer stripes outside it to the right.

**Key message:** The blind spot is a property of conventional widefield imaging, not a defect of the lens.

**Transition:** The lens cannot see the layers directly. Can we change how they look, so that it can?

---

## 3. Two OTFs overlap to make a new one (≈600 words — centrepiece)

- **One day:** this section is the turning point of the story. Let the reader feel the discovery before naming it.

### First, multiply (the reason to look for an overlap)
- Fluorescence is a product: a spot is bright only if there are molecules there **and** light reaches them. Object × illumination.
- **Show it physically first.** Lay one set of stripes over another, like two fences seen one behind the other. Where bright meets bright, a new pattern appears, with a spacing and direction of its own. Neither original pattern contains it.
- **Then the one line of maths:** cos α cos β = ½[cos(α + β) + cos(α − β)], with α = 2πK_obj·r and β = 2πK_illum·r. Multiplying two patterns gives their sum and difference frequencies.
- **Apply it to the layers.** K_obj = (0, 1.2) µm⁻¹ lies in the missing cone, and uniform illumination leaves it there. Light it with tilted stripes, K_illum = (3.0, 0.6):
  - the difference, K_obj − K_illum = (−3.0, 0.6), lies **inside** the detection OTF: the lens transfers it;
  - the sum, (3.0, 1.8), lies outside and is lost. One copy is enough.
- So the hidden layers reach the detector in disguise, as tilted stripes. Since we know the illumination, we know what to add back: (−3.0, 0.6) + (3.0, 0.6) = (0, 1.2).
- **The question that leads to the overlap:** this was one pattern. Which other illumination patterns would reveal the same layers, and how strongly?

### Reverse the lens
- The same lens can make those patterns. Here the light is coherent: beams from two aperture points cross in the sample and make stripes, with K = k₁ − k₂ as before.
- This gives an **illumination OTF**. Assuming the same wavelength and the same pupil, it is identical to the detection OTF. State the assumption; real excitation and emission wavelengths generally differ.
- Every useful pair obeys one rule: **K_illum + K_det = K_obj**, with each part inside its own OTF.

### The geometric construction (the core of the article)
- For a given object frequency, displace a copy of the illumination OTF by that frequency.
- Overlap it with the unshifted detection OTF. Every overlap point is one pair that obeys the rule above.
- **Geometric overlap, which frequencies?** Overlap = accessible. No overlap = not accessible.
- **Weighted overlap, how strongly?** Multiply the two transfer strengths at every overlap point and add them all up, in three dimensions. The result is the value of the new OTF at that one frequency. **Only now** introduce the term *convolution* for this step.
- Say that the overlap area in the figure is a cross-section and does not itself give the strength.
- Repeat for all object frequencies: the missing cone fills in.
- **The same step seen in space (one sentence, needed by Sections 4 and 5):** multiplying two PSFs at every point in space is the same as overlapping their OTFs in this way. Define the PSF here: the blurred spot a single point produces.
- Avoid Fourier-transform formalism; state this equivalence as a fact.
- Caveat to state in prose: this predicts which frequencies *can* be recovered. A fixed illumination pattern alone only moves frequencies onto the camera; recovery needs an implementation (Sections 4–6).

**Figure 2 — Two OTFs overlap to form an effective OTF** (GIF and still share one figure number)

![](Figure_2.gif)

![[Figure_2_still.png]]

- **GIF, two stacked panels on the same axes** (23 s loop):
  - Top, **geometric overlap**: the detection OTF support (blue) stays fixed, the illumination OTF support (orange) slides by K, and the overlap is green. It shows whether K is accessible.
  - Bottom, **weighted 3D integral**: the new OTF fills in one value per shift. It shows how strongly K is transferred.
- **Sequence:** the two OTFs start on top of each other; the shift moves up the axis and pauses at K = (0, 1.2), where arrows show (−3.0, 0.6) + (3.0, 0.6) = (0, 1.2); then all other shifts are swept.
- **Final still:** one original OTF above, the finished new OTF below with the original outlined inside it. No missing cone remains.
- **Number to quote:** at (0, 1.2) the new OTF has about 30% of its peak value.
- **Wording:** the message is the filled missing cone. Say nothing about how far the new OTF reaches sideways, and avoid "doubles the resolution". The colours use a log scale, so weak values look stronger than they are.
- **Caption:** **Figure 2. Two OTFs overlap to make a new one.** Top: the illumination OTF slides across the fixed detection OTF. Where they overlap, the frequency K is accessible. Bottom: the overlap, weighted by both transfer strengths and summed in 3D, gives the strength of the new OTF at that K. The layers at (0, 1.2) µm⁻¹, missed by either OTF alone, are now transferred. Idealised matched lobes, 500 nm, NA 1.2, water; both panels are cross-sections; logarithmic colour scale.
- **Alt text:** Top: a two-lobed blue OTF stays fixed while an orange copy slides over it, with the overlap in green. Bottom: a larger green OTF fills in step by step, until it covers the gap between the original lobes.

**Key message:** Combining what illumination and detection each transfer gives access to frequencies neither could reach alone. The missing cone is a limit of one OTF, not of the lens.

**Transition:** The overlap tells us which frequencies can be reached, and how strongly. Because of that, we can build a microscope that measures them. How?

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
- **One event, not two:** two-photon absorption is a single second-order quantum transition. The molecule passes through *virtual* intermediate states, which it never occupies, and takes up both photons together. It does not absorb one photon and then another.
- The rate of this one transition grows with the *square* of the local intensity. With intensity proportional to h_ill, the excitation follows **h_ill²** (unsaturated regime).
- Put the two side by side. **The text must carry this comparison**, because Figure 3 shows only the two-photon half:
  - Confocal: h_ill · h_det ≈ h²
  - Two-photon: h_ill²
- Same square, so the same overlap as Figure 2: here the illumination OTF overlaps with a copy of itself. Do not repeat the construction.
- What this means in the sample: out-of-focus fluorescence is barely generated. Add up the light over a whole plane: the sum of I is the same at every depth, but the sum of I² peaks at the focus (Figure 3, right).
- No small pinhole needed: scan the focus and collect all the fluorescence.
- **What squaring buys is depth (the point of this section):**
  - *Gain:* squaring extends the OTF and fills the missing cone.
  - *Loss:* two-photon needs about twice the wavelength, and a longer wavelength shrinks the OTF again.
  - *Net:* the cutoff is back where it started, but the missing cone stays filled. **That is the key result: we gain sectioning.**
  - *Qualify it:* the same cutoff does not mean the same resolution. The cutoff says where transfer ends; resolution also depends on how strongly frequencies are transferred before that. Give no numbers for lateral resolution.
- Name the comparison: this is two-photon at 800 nm against ordinary one-photon widefield at 400 nm, the same energy per excitation. Along the axis, both OTFs have the same limit (1.89 µm⁻¹), but only the two-photon one has no gap (our own calculation).
- Why accept the longer wavelength: near-infrared light scatters less, so it reaches deeper into tissue. That is a second gain in depth.
- The layers at (0, 1.2) now come through: the two-photon axial limit is 1.89 µm⁻¹. They are weaker than in the ideal confocal case (about 8% of peak, against about 30%).
- The nonlinearity is in excitation intensity, not in fluorophore density. It is special to two-photon: confocal gets its square with ordinary linear fluorescence.

**Figure 3 — Two photons in, one photon out**

![[Figure_3.png]]

- **Left, energy levels:** one transition from the ground state to the excited state, drawn as two stacked red arrows that meet at a dashed virtual state. A small downward arrow marks the nonradiative relaxation between the two excited levels. Then one blue photon is emitted.
- **Right, signal against distance from focus:** ∬ I dx dy is flat (one-photon); ∬ I² dx dy peaks at the focus (two-photon), about 0.7 µm wide at half height.
- **For the text:** the integral runs over the whole plane, x and y. Along x alone it would not be flat.
- **Photon colours:** 800 nm is near-infrared and is drawn red. Two such photons carry the energy of one 400 nm photon, so blue emission fits.
- **Caption:** **Figure 3. Two-photon excitation: the molecule does the squaring.** Left: a molecule absorbs two red photons in a single transition through a virtual state, loses a little energy without emitting light, and emits one blue photon. Right: the excitation light I, summed over the whole plane at depth z, is the same at every depth, so one-photon fluorescence cannot tell where the focus is. The sum of I² peaks at the focus. The gain is in depth. Calculated for an ideal focus at 800 nm (near-infrared, drawn red), NA 1.2, water. Energy levels are schematic.
- **Alt text:** Left: an energy-level diagram with two stacked red arrows up through a dashed virtual state, a small downward arrow between the two excited levels, and one blue arrow down to the ground state. Right: a graph against distance from focus, with a flat line for the integral of I and a narrow peak at zero for the integral of I squared.

**Key message:** Confocal squares the response with a pinhole. Two-photon lets the molecule do the squaring, and the gain is depth.

**Transition:** But both must scan a spot, point by point. Can a camera record the mixed signal in a few exposures?

---

## 6. Structured illumination: a camera records the overlap (≈400 words)

- **Until finally:** instead of multiplying two PSFs, multiply the *object* by a striped light pattern, across the whole field at once.
- Object: diagonal stripes, 1 + a cos(2πK_obj·r), with K_obj = (0.8, 1.2) µm⁻¹. It lies in the missing cone, so a widefield image shows nothing.
- Illumination: vertical stripes, 1 + b cos(2πK_illum·r + φ), with K_illum = (2.4, 0) µm⁻¹.
- Use the multiplication from Section 3; do not derive it again. The fluorescence contains two shifted copies: K_obj + K_illum = (3.2, 1.2) and K_obj − K_illum = (−1.6, 1.2). Both lie inside the detection OTF, so both are recorded.

**Part A, the illustration (Figure 4): bring the hidden modulation back**
- Take three exposures with the stripes at phases 0, 2π/3, 4π/3. Multiply each recorded signal by its own stripes, which moves both copies back to K_obj. Add the three products: the unwanted phase-dependent terms cancel, and a constant background remains.
- Multiplying first is essential. Adding the three raw signals only gives back the widefield image.
- **What is recovered:** the right spatial frequency and the right phase, so the stripes appear in the right place with the right tilt. **What is not:** the original contrast. Each copy was weakened by the OTF on its way through the lens, so the recovered amplitude is weighted by the average of the two transfer strengths. In the example these differ: the (−1.6, 1.2) copy comes through about twice as strongly as the (3.2, 1.2) copy.
- So never write that the method returns "the original object". For a real object with many frequencies, each one is weighted differently.
- **Precision for real samples:** multiply by the varying part of the stripes only. Their constant level would add the blurred widefield image back in.

**Part B, the standard method: optical-sectioning structured illumination**
- Neil et al. (1997) also take three exposures at the same three phases, but they do not shift frequencies back. At each pixel they extract the *modulation amplitude*, how strongly the signal changes as the stripes move:
  I_section ∝ √[(I₁ − I₂)² + (I₁ − I₃)² + (I₂ − I₃)²]
- **Why that is a section:** the pattern in the sample does not fade with depth, but its *image* does. An in-focus layer changes strongly as the stripes move. An out-of-focus layer hardly changes, so its differences are near zero.
- **How the two differ:** Part A is linear, so an OTF describes it. Part B takes squares and a root, so it is not a linear filter and no single OTF describes it. Present Figure 4 as an illustration of *why* the information is there, not as the method of Neil et al.
- This is nonlinear *processing* of the recorded images. The excitation stays linear.

**Both**
- Advantage: one section from three exposures, not a point scan. A volume still needs several depths.
- Limit to name: a purely transverse pattern adds no axial frequency of its own, so the axial reach stays at the detection limit of 1.51 µm⁻¹, against 3.03 for ideal confocal.
- Brief mention: 3D super-resolution SIM uses more illumination components and reconstruction to extend the frequency range. Do not explain it.

**Figure 4 — Bringing a hidden object into view**

![[Figure_4.png]]

- **Top, in the sample:** diagonal object × striped illumination = fluorescence, a slanted grid of spots.
- **Middle, on the OTF:** K_obj (0.8, 1.2) is outside. Arrows of length K_illum move it right to (3.2, 1.2) and left to (−1.6, 1.2), both inside.
- **Bottom, "Recovering the hidden modulation":** three rows, one per stripe position, each showing recorded signal × its own stripes = product. Adding cancels the unwanted phase-dependent terms. The result is labelled "Recovered object modulation": same frequency and phase as the object, with its contrast stretched for display.
- **For the text:** the panels are x–z cross-sections, so each "recorded signal" is a slice through a stack taken at many focus depths. A camera does not record an axial cross-section directly.
- **Caption:** **Figure 4. Structured illumination brings a hidden object into view.** Top: a diagonal object multiplied by striped illumination. Middle: the object frequency K_obj = (0.8, 1.2) µm⁻¹ lies outside the detection OTF support. Stripes at K_illum = (2.4, 0) µm⁻¹ create copies at K_obj + K_illum and K_obj − K_illum, and both lie inside. Bottom: the stripes are placed at three positions. Each recorded signal is multiplied by its own stripe pattern, which moves both copies back to K_obj, and the three products are added. The unwanted phase-dependent terms cancel. The object's modulation is recovered with its original frequency and phase, but its contrast is weighted by the OTF. This illustrates the principle; standard optical-sectioning microscopes extract the modulation amplitude instead. Simulated without noise, 500 nm, NA 1.2, water; cross-sections through a focus stack, optical axis vertical; background level reduced and contrast stretched for display; mirror-image frequencies not drawn.
- **Alt text:** Top: diagonal stripes times vertical stripes gives a slanted grid of spots. Middle: the two-lobed detection OTF support with the object frequency in the gap between the lobes and arrows moving it left and right to a point inside each lobe. Bottom: three rows, each a recorded signal times its own stripe pattern giving a product; the three products add up to diagonal stripes with the same spacing and tilt as the object.

**Key message:** Stripes carry hidden depth information to where the camera can record it. Three exposures are enough to measure it, with no point scanning.

**Transition:** Three instruments, one idea. What has it changed?

---

## 7. Slicing with light (≈150 words)

- **Ever since:** return to the opening question. We can image samples in 3D without slicing them, and because nothing is cut, the cell can stay alive.
- Summary of the three implementations of one principle. **Rendered as a PNG table image**, with its own caption, alt text, and source (not a Markdown table):

  | Technique | What gets multiplied | Readout |
  |---|---|---|
  | Confocal | Illumination × detection sensitivity (pinhole) | Matched spot scanning |
  | Two-photon | Illumination × illumination (molecule) | Focus scanning |
  | Structured illumination | Object × selected illumination pattern | Phase-shifted camera exposures |

![[Table.png]]

- **Caption:** **Table. Three ways to make the overlap.** Three different hardware routes, one principle: multiplication. Source: author's own summary.
- **Alt text:** Confocal: illumination times detection sensitivity, set by the pinhole, read out by matched spot scanning. Two-photon: illumination times illumination, set by the molecule, read out by focus scanning. Structured illumination: object times one selected illumination pattern, read out by phase-shifted camera exposures.

- Closing: the microscope does not create information about the object. The layers were there all along; the light from them just could not reach the image. Multiplying makes what was out of reach measurable.

**Key message:** Three different hardware routes, one principle: multiply, and hidden depth becomes measurable.

---

## Figure plan (summary)

| Figure | Section | Content | Name in this outline | Project file |
|---|---|---|---|---|
| Feature image | Opening | 3D fluorescent cell with optical section; no equations or schematics | To do | To do |
| 1 | 2 | Three patterns and where each falls relative to the OTF support | `Figure_1.png` | `figures/figure1_missing_cone.png` |
| 2 | 3 | Geometric overlap → weighted 3D integral → new OTF | `Figure_2.gif`, `Figure_2_still.png` | `figure2/figure2_overlapping_otfs.gif`, `figure2/figure2_final_still.png` |
| 3 | 5 | Energy levels; ∬ I flat, ∬ I² peaked | `Figure_3.png` | `figures/figure3_two_photon.png` |
| 4 | 6 | Object × stripes, shift into the OTF, recover the modulation from three exposures | `Figure_4.png` | `figures/figure4_diagonal_object.png` |
| Table image | 7 | Three-technique summary | `Table.png` | `figures/table_three_techniques.png` |

**Count note:** Four explanatory figures, as the brief asks. The Section 7 PNG is counted as a table, not a fifth figure.

Calculated figures must be generated by a reproducible Python script; the feature image is separate.

---

## References

Checked on 2 January 2027 against publisher pages, PubMed/PMC and library or index records. "Full text" and "abstract" say how much of the source was read for the claim.

| # | Reference | Use it for | Support for the claim |
|---|---|---|---|
| 1 | Zhang, J., Qiao, W., Jin, R., Li, H., Gong, H., Chen, S.-C., Luo, Q. & Yuan, J. (2025). Optical sectioning methods in three-dimensional bioimaging. *Light: Science & Applications* 14, 11. https://doi.org/10.1038/s41377-024-01677-x | General review of the methods (Sections 1 and 7) | ✓ Most of the full text. It is a review of optical sectioning. The part read does not mention the missing cone, so do not cite it for that. |
| 2 | Sheppard, C. J. R., Castello, M., Tortarolo, G., Zunino, A., Slenders, E., Bianchini, P., Vicidomini, G. & Diaspro, A. (2023). Background rejection in two-photon fluorescence image scanning microscopy. *Photonics* 10(5), 601. https://doi.org/10.3390/photonics10050601 | Missing cone means no sectioning (Section 2); two-photon excitation gives optical sectioning (Section 5) | ✓ Full text says both. Its main topic is image scanning microscopy, so cite it only for these points. |
| 3 | Denk, W., Strickler, J. H. & Webb, W. W. (1990). Two-photon laser scanning fluorescence microscopy. *Science* 248(4951), 73–76. https://doi.org/10.1126/science.2321027 | Two-photon excitation, intensity squared, signal confined to the focus (Section 5) | ✓ Abstract |
| 4 | Neil, M. A. A., Juškaitis, R. & Wilson, T. (1997). Method of obtaining optical sectioning by using structured light in a conventional microscope. *Optics Letters* 22(24), 1905–1907. https://doi.org/10.1364/OL.22.001905 | Sectioning from one stripe frequency and three stripe positions (Section 6) | ✓ Abstract. The formula in Section 6 is confirmed by refs. 9 and 10, which credit this paper. |
| 5 | Gustafsson, M. G. L., Shao, L., Carlton, P. M., Wang, C. J. R., Golubovskaya, I. N., Cande, W. Z., Agard, D. A. & Sedat, J. W. (2008). Three-dimensional resolution doubling in wide-field fluorescence microscopy by structured illumination. *Biophysical Journal* 94(12), 4957–4970. https://doi.org/10.1529/biophysj.107.120345 | The missing cone of the widefield OTF (Section 2); the 3D SIM mention (Section 6) | ✓ Full text says both. **Corrected:** earlier versions gave the journal as *PNAS*. |
| 6 | Nakamura, O. & Kawata, S. (1990). Three-dimensional transfer-function analysis of the tomographic capability of a confocal fluorescence microscope. *J. Opt. Soc. Am. A* 7(3), 522–526. https://doi.org/10.1364/JOSAA.7.000522 | Confocal fluorescence has no missing cone (Sections 3 and 4) | ✓ Abstract says so directly. **New.** |
| 7 | Gu, M. & Sheppard, C. J. R. (1995). Comparison of three-dimensional imaging properties between two-photon and single-photon fluorescence microscopy. *Journal of Microscopy* 177(2), 128–137. https://doi.org/10.1111/j.1365-2818.1995.tb03543.x | Two-photon against one-photon 3D OTFs (Section 5) | Partly. The abstract confirms that it compares these OTFs. Read the paper before citing it for any number. **New.** |
| 8 | Benninger, R. K. P. & Piston, D. W. (2013). Two-photon excitation microscopy for the study of living cells and tissues. *Current Protocols in Cell Biology*, Unit 4.11. https://doi.org/10.1002/0471143030.cb0411s59 | Two-photon absorption is a single event; about twice the wavelength makes two-photon resolution poorer than ideal confocal; longer wavelengths scatter less (Section 5) | ✓ Full text says all three. |
| 9 | Chen, X., Zhong, S., Hou, Y., Cao, R., Wang, W., Li, D., Dai, Q., Kim, D. & Xi, P. (2023). Superresolution structured illumination microscopy reconstruction algorithms: a review. *Light: Science & Applications* 12, 172. https://doi.org/10.1038/s41377-023-01204-4 | The 3D fluorescence OTF and its missing cone (Section 2); sectioning is a different goal from lateral resolution; the three-phase formula; weighting by the OTF (Section 6) | ✓ Full text says all four. **New.** |
| 10 | O'Holleran, K. & Shaw, M. (2014). Optimized approaches for optical sectioning and resolution enhancement in 2D structured illumination microscopy. *Biomedical Optics Express* 5(8), 2580–2590. https://doi.org/10.1364/BOE.5.002580 | Difference between the method of Neil et al. and linear, OTF-based reconstruction; out-of-focus light comes from the missing cone (Section 6) | ✓ Full text says both, and gives the three-phase formula. **New.** |
| 11 | So, P. T. C., Dong, C. Y., Masters, B. R. & Berland, K. M. (2000). Two-photon excitation fluorescence microscopy. *Annual Review of Biomedical Engineering* 2, 399–429. https://doi.org/10.1146/annurev.bioeng.2.1.399 | Virtual intermediate states and higher-order transitions; longer wavelength gives a wider PSF; why one-photon has no depth discrimination (Section 5) | ✓ Full text says all three. **New.** |
| 12 | Conchello, J.-A. & Lichtman, J. W. (2005). Optical sectioning microscopy. *Nature Methods* 2, 920–931. https://doi.org/10.1038/nmeth815 | Computational sectioning as an alternative to cutting (Section 1); confocal background (Section 4) | ✓ Abstract. **New.** |
| 13 | Stelzer, E. H. K. (2024). Optical sectioning in fluorescence microscopies is essential for volumetric measurements. *Methods in Microscopy* 1(2), 107–118. https://doi.org/10.1515/mim-2024-0008 | Better resolution alone does not explain optical sectioning (Terms, Section 5) | ✓ Full text says so. **New.** |

### Candidates dropped

- **Streibl (1985), *J. Opt. Soc. Am. A* 2(2), 121–127.** It exists and the details are right, but its theory is for light transmitted through weakly scattering objects, not fluorescence. Ref. 5 fits Section 2 better.
- **Wilson & Sheppard (1984), *Theory and Practice of Scanning Optical Microscopy*, Academic Press.** The book exists, but its contents could not be checked. Ref. 6 supports the claim directly.

### Still without a source

- **Equal cutoffs for two-photon at 800 nm and one-photon at 400 nm (Section 5):** refs. 8 and 11 support the wavelength penalty, but no source read so far states that the cutoffs are equal. It follows from our own calculation, as does the 1.89 µm⁻¹ axial limit. Present both as such. Ref. 7 is the most likely source if you can open the full paper.
- **Cutoff against resolution (Terms, Section 5):** ref. 13 separates sectioning from resolution, and ref. 9 separates sectioning from *lateral* resolution. No source read so far states the cutoff point directly. Candidate, not read: Sheppard et al. (2016), "Interpretation of the optical transfer function", *Optics Express* 24(24), 27280, https://doi.org/10.1364/OE.24.027280.
- **Feature image rights:** source and licence not yet identified.

---

## Open items before Gate B

1. Decide the feature image source.
2. Find a source that states the two-photon cutoff argument and the cutoff-versus-resolution point, or keep them marked as our own reasoning (see "Still without a source").

**Title alternatives:** "Slicing with Light"; "The Microscope's Blind Spot, and How to Fill It".
