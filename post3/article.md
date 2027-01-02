<!--
MEDIUM PUBLISHING METADATA (not article prose)
Status: HUMAN REVIEW / Gate B draft / not yet published
Revision: 2027-01-02 — v2, review edits applied to the first prose draft

Medium title: How Microscopes Slice with Light
Medium subtitle: One multiplication lets a microscope see depth without cutting the sample.
Medium topics (choose up to five):
  - Physics
  - Optics
  - Microscopy
  - Fluorescence
  - Science
SEO title: How Microscopes Slice with Light: Optical Sectioning
SEO description: Why does a microscope have a blind spot for depth? Discover how confocal, two-photon and structured illumination microscopy recover hidden spatial frequencies.
Suggested preview title: How Microscopes Slice with Light
Suggested preview subtitle: How multiplication reveals hidden depth in a microscope
Publication: Science Spectrum (select at publishing time, if approved)
Canonical URL: [leave blank unless an earlier original is the canonical source]
Featured image: Feature.webp
Featured-image caption: Mouse kidney tissue, shown with simulated widefield blur on the left and a confocal optical section on the right. Image data: Genevieve Buckley, Monash Micro Imaging (2018), via scikit-image, CC0; recoloured and processed by the author.
Featured-image alt text: Fluorescent kidney tissue in turquoise, blue and orange. On the left the structures are hazy; on the right the tissue is sharply delineated against black.
Suggested excerpt: Focusing a microscope on a plane does not isolate it from the rest of the sample. The problem can be understood in terms of a missing cone of spatial frequencies. Three very different microscopy techniques overcome this limitation using the same mathematical operation: multiplication.
-->

# How Microscopes Slice with Light
## One multiplication lets a microscope see depth without cutting the sample.

![Feature image](Feature.webp)
> Caption: Mouse kidney tissue, shown with simulated widefield blur on the left and a confocal optical section on the right. Image data: Genevieve Buckley, Monash Micro Imaging (2018), via [scikit-image](https://scikit-image.org/docs/0.23.x/api/skimage.data.html#skimage.data.kidney), CC0; recoloured and processed by the author.
> Alt text: Fluorescent kidney tissue in turquoise, blue and orange. On the left the structures are hazy; on the right the tissue is sharply delineated against black.

## Looking inside a cell

Suppose we want to see what happens inside a living cell. We can label the structures we are interested in with molecules that emit light when we illuminate them. This is the principle of fluorescence microscopy. By adjusting the focus of the microscope, we can look at different depths inside the cell.

There is a problem, though. Fluorescent molecules above and below the focal plane also emit light, and some of that light reaches our camera. We can bring one layer into focus, but we cannot stop seeing the other layers. In a sufficiently thick sample, the light from those layers can make it difficult to see the structures in focus.

One way to study the internal structure of a specimen is to cut it into thin slices. We can look at each slice individually and combine the images to build a three-dimensional picture. Alternatively, we can use computational techniques to extract information from a stack of images taken at different focus positions [1]. But what if we could arrange the optics of the microscope so that only a thin layer contributes significantly to each image?

We can understand why this is possible by looking at what a lens does to spatial frequencies.

## A lens with a blind spot

Imagine alternating layers of high and low concentrations of fluorescent molecules, following a sinusoidal pattern. The number of periods per micrometre is its spatial frequency. If we tilt the layers, the concentration varies both sideways and along the optical axis.

Light from a single fluorescent molecule can reach a point in the image through every part of the lens aperture. Light travelling along these different paths interferes when it arrives there.

Take just two points in the aperture. The corresponding plane-wave components have spatial-frequency vectors **k**₁ and **k**₂. Their interference contributes a sinusoidal pattern to the image of the molecule, with spatial-frequency vector

$$
\mathbf{K}=\mathbf{k}_1-\mathbf{k}_2.
$$

Light from different fluorescent molecules, however, is mutually incoherent. Their brightness patterns add. If the molecules follow a sinusoidal distribution with the same frequency, the sinusoidal contributions reinforce rather than washing out. Each pair of aperture points contributes to transferring a particular spatial frequency of the object.

There may be many pairs contributing to the same **K**. Their weighted contributions determine how strongly this frequency is transferred. We call the function that describes this transfer the optical transfer function, or OTF. The region of spatial frequencies it transfers at all is its *support*.

![Figure 1](Figure_1b.png)
> Caption: **Figure 1.** Three fluorescent patterns and their positions in spatial-frequency space. Purely axial layers at (0, 1.2) µm⁻¹ fall in the missing cone; tilted stripes at (3.0, 0.6) µm⁻¹ lie inside the OTF support. Finer stripes at (6.0, 1.2) µm⁻¹ fall outside it. The shaded region shows the support, not transfer strength. Idealised aberration-free lens, wavelength 500 nm, numerical aperture (NA) 1.2, water immersion. Cross-sections in the lateral x and axial z directions. Image by author.
> Alt text: Three panels show horizontal layers, tilted stripes and finer stripes. Arrows point from them to a hatched gap, a blue OTF lobe and a position outside the lobe, respectively.

We can find pairs of aperture points that transfer tilted stripes, but none that transfer a nonzero, purely axial spatial frequency. The plane-wave vectors allowed by the lens lie on a forward-facing spherical cap: two distinct vectors there always differ sideways. Figure 1 shows the resulting gap around the axial direction. It is called the **missing cone** [2,3].

Our alternating flat layers fall in this cone. An ideal, laterally uniform fluorescent sheet contributes the same brightness to a widefield image regardless of how far it lies from the focal plane. We cannot distinguish a stack of such layers from a uniform distribution of the same total fluorescence simply by changing the focus.

## Two OTFs overlap to make a new one

So far, we have illuminated our sample uniformly. In the linear, unsaturated regime, the fluorescence emitted at each point is proportional to the product of the concentration of fluorescent molecules and the local intensity of the illumination.

What happens if the illumination itself contains stripes?

Let α and β be the phases of the object and illumination modulations. The product of their two sinusoidal patterns contains frequencies that neither pattern contains on its own:

$$
\cos\alpha\cos\beta=\frac{1}{2}[\cos(\alpha+\beta)+\cos(\alpha-\beta)].
$$

We express all frequencies in sample coordinates, in cycles per micrometre. At position **r**, we can therefore write the phases in terms of the object and illumination frequency vectors:

$$
\alpha=2\pi\mathbf{K}_{\mathrm{obj}}\cdot\mathbf{r},\qquad
\beta=2\pi\mathbf{K}_{\mathrm{illum}}\cdot\mathbf{r}.
$$

Multiplication gives us two new spatial frequencies:

$$
\mathbf{K}_{\mathrm{obj}}+\mathbf{K}_{\mathrm{illum}},\qquad
\mathbf{K}_{\mathrm{obj}}-\mathbf{K}_{\mathrm{illum}}.
$$

The actual concentration and intensity also have positive background levels; we are considering what happens to their varying parts.

Let's try this with the layers in Figure 1. The object frequency is (0, 1.2) µm⁻¹. We illuminate it with a pattern of tilted stripes, with spatial frequency (3.0, 0.6) µm⁻¹. The difference frequency is then (−3.0, 0.6) µm⁻¹, which lies inside the left lobe of the detection OTF. The sum frequency, (3.0, 1.8) µm⁻¹, falls outside it.

The layers we could not see now produce a visible pattern of tilted stripes. Knowing the illumination pattern, we can associate the recorded stripes with the original layers.

Which other illumination patterns could we use to achieve the same result?

If we send coherent light through two points of the lens aperture, the waves interfere in the sample. The spatial frequency of the resulting intensity pattern is again the difference between the two vectors. We can generate frequencies within the same type of two-lobed region we found for detection. A focused spot contains all these stripe patterns at once.

For an idealised lens with the same pupil and wavelength in illumination and detection, the OTF describing the intensity distribution of a focused illumination spot is identical to the detection OTF. In practice, excitation and fluorescence usually have different wavelengths, so their OTFs differ in size.

For our object frequency to be accessible, we need to find an illumination frequency and a detection frequency whose sum is the object frequency:

$$
\mathbf{K}_{\mathrm{obj}}=\mathbf{K}_{\mathrm{illum}}+\mathbf{K}_{\mathrm{det}}.
$$

We can find all such combinations geometrically. Keep the detection OTF fixed and slide a copy of the illumination OTF along by the object frequency, as in Figure 2. Because the idealised OTFs are symmetric under inversion, every point in the overlap represents a pair of frequencies satisfying our equation. If there is no overlap, the object frequency is inaccessible.

![Figure 2](Figure_2b.gif)
> Caption: **Figure 2.** The illumination OTF (orange) moves across the fixed detection OTF (blue). Their overlap (green) shows which combinations of frequencies are possible. Multiplying the transfer strengths at every overlap point and integrating in three dimensions gives one value of the effective OTF in the lower panel. Repeating this for every shift fills the missing cone. Idealised matched wavelengths and pupils, 500 nm, NA 1.2, water immersion; both panels are cross-sections. The lower panel uses a logarithmic colour scale. Image by author.
> Alt text: An orange two-lobed region slides over a stationary blue region. Their changing green overlap corresponds to values filling a larger OTF below.

We also want to know how strongly the object frequency is transferred if we combine all these possibilities. For each pair we multiply the two OTF values and then sum over all pairs. Note that we have to do this in three dimensions; the area shown in the upper panel of Figure 2 is only a cross-section. The mathematical operation is called a convolution.

Repeating the convolution for every displacement gives us the new OTF in the lower panel. The original missing cone is gone. For our layers at (0, 1.2) µm⁻¹, the calculated transfer is approximately 30% of its peak value in this idealised matched system.

![Figure 2 (final frame)](Figure_2_still(1).png)
> Caption: **Figure 2 (final frame).** The convolution of two matched OTFs gives a new effective OTF with no missing cone in this ideal model. The dashed outline in the lower panel marks the original support. Logarithmic colour scale; weakly transferred frequencies appear more prominent than on a linear scale. Image by author.
> Alt text: The conventional blue two-lobed OTF above has an axial gap. The broad green effective OTF below fills that gap.

The three-dimensional brightness distribution a microscope produces from a single fluorescent point is its point spread function (PSF). Multiplying two PSFs in real space is mathematically equivalent to convolving their OTFs. If we build a microscope whose response is the product of two PSFs, we get the OTF we just calculated.

## Confocal microscopy: a pinhole makes the overlap physical

Instead of illuminating the entire sample, we focus our excitation light onto a spot inside it. In the detection path, we put a small pinhole in a plane where the microscope forms an image of the focus.

A molecule in the focus is strongly illuminated, and its fluorescence is concentrated at the pinhole. A molecule away from the focus receives less light, and its image is spread out over a larger area, so a smaller fraction of its fluorescence passes through the pinhole.

For a sufficiently small pinhole, the effective response of the microscope is the product of the illumination intensity PSF and the detection sensitivity PSF (denoted by the subscripts ill and det):

$$
h_{\mathrm{conf}}(\mathbf{r})=h_{\mathrm{ill}}(\mathbf{r})\,h_{\mathrm{det}}(\mathbf{r}).
$$

If the two PSFs are identical, this is simply their square, h². So the confocal microscope realises the convolution in Figure 2 by multiplying illumination and detection sensitivity. Its OTF has no missing cone [4]. A larger pinhole collects more fluorescence but reduces its ability to reject light from other depths.

To make an image, we scan the illumination spot and its corresponding detection point together through the sample. We assign the measured fluorescence to the position of the focus at which it was recorded. By changing the depth of the focus, we can build up a stack of optical sections.

But could we arrange for the molecules away from the focus to produce very little fluorescence in the first place?

## Two-photon microscopy: the molecule does the squaring

In 1990, Winfried Denk, James Strickler and Watt Webb built a scanning microscope around two-photon excitation: two photons that together carry the required energy excite a molecule [5]. The photons are absorbed in a single quantum transition involving virtual intermediate states. In the unsaturated regime the transition rate is proportional to the square of the light intensity, I².

In an ideal transparent sample, the integral of the illumination intensity I over a transverse plane remains constant as we move away from the focus. The beam gets wider and less intense. But if we square the intensity before summing over the plane, we obtain a much larger value when the light is concentrated at the focus (Figure 3).

![Figure 3](Figure_3(1).png)
> Caption: **Figure 3.** A two-photon transition (left) excites a molecule, which can then relax and emit fluorescence. On the right, the transverse integral of I remains constant with distance from the focus, whereas the integral of I² peaks at the focus, with a width at half maximum of approximately 0.7 µm. Both curves are separately normalised to their in-focus value. Calculated for an ideal focus at 800 nm (near-infrared, illustrated in red), NA 1.2, water immersion. Energy levels are schematic. Image by author.
> Alt text: A schematic energy-level diagram shows one two-photon excitation, nonradiative relaxation and emission of a blue photon. Beside it are a flat orange line for the integrated intensity and a green peak at the focus for the integrated squared intensity.

The molecule has done the multiplication for us. Instead of the product of illumination and detection PSFs in confocal microscopy, we have the square of the illumination PSF. Its OTF is the convolution of the illumination OTF with itself. We can scan the focus and collect the fluorescence without a confocal pinhole [2,6].

Two 800 nm photons carry the energy of one 400 nm photon. At fixed numerical aperture and immersion index, doubling the wavelength halves all the OTF’s spatial-frequency coordinates. Convolving the OTF with itself doubles its maximum axial coordinate. In our ideal comparison, this maximum is therefore the same as for a conventional microscope at 400 nm, neglecting the difference between single-photon excitation and emission wavelengths.

We have gained sectioning. By our own calculation, both OTFs reach the same axial limit of 1.89 µm⁻¹, but only the two-photon OTF does so along the axis itself. Equal limits do not mean equal resolution, which also depends on transfer strengths. Our layers at (0, 1.2) µm⁻¹ come through at about 8% of peak, against about 30% for the ideal 500 nm confocal system.

Near-infrared light also generally scatters less in tissue, allowing us to look deeper into suitable samples [6].

Both techniques we have considered so far require scanning a focused spot. Could we instead illuminate and image an entire field of view with a camera?

## Structured illumination: a camera records the mixed frequencies

Let's go back to multiplying the object by an illumination pattern. We choose a single spatial frequency and illuminate the whole sample with stripes.

Figure 4 shows an object consisting of diagonal stripes, with spatial frequency (0.8, 1.2) µm⁻¹. The conventional detection OTF does not transfer this frequency. We illuminate the object with vertical stripes of spatial frequency (2.4, 0) µm⁻¹. The two copies of the object's modulation produced by the multiplication have frequencies (3.2, 1.2) and (−1.6, 1.2) µm⁻¹. Both are inside the detection OTF.

The camera can record these mixed frequencies. How do we get back to the original modulation?

We take three images, shifting the illumination stripes by one-third of a period each time. Adding the images directly cancels the shifted contributions. Instead, we multiply each image by the varying part of its own illumination pattern. This shifts a copy of the modulation back to its original spatial frequency. Adding the three products cancels the unwanted phase-dependent terms, leaving the recovered modulation and a constant background in our example.

![Figure 4](Figure_4.jpeg)
> Caption: **Figure 4.** Diagonal object stripes multiplied by vertical illumination stripes produce two shifted copies of the object modulation inside the detection OTF. Three images are taken at illumination phases 0°, 120° and 240°. Multiplying each recorded signal by its matching modulation pattern and adding recovers the original spatial frequency and phase, with modified contrast. This is a linear illustration of frequency recovery, not the standard nonlinear optical-sectioning algorithm. Simulated without noise at 500 nm, NA 1.2, water immersion; x–z cross-sections through a focus stack, not individual camera frames. Background reduced and recovered contrast rescaled for display; conjugate frequencies omitted. Image by author.
> Alt text: Diagonal stripes and vertical stripes multiply to give a slanted grid. A frequency plot shows arrows moving an inaccessible object frequency into the blue lobes. Three rows of recorded signals multiplied by matching stripe patterns combine into diagonal stripes.

We recover the correct spatial frequency and phase of the object's modulation, but not necessarily its original contrast. Each of the two copies has been weighted by the detection OTF. The recovered amplitude is proportional to the average of these two transfer strengths.

In 1997, Neil, Juškaitis and Wilson showed how to obtain optical sections with three phase-shifted exposures [7]. Rather than shifting the mixed frequencies back as in Figure 4, they measured how much the brightness at each camera pixel changed as the illumination stripes moved. If the three recorded brightness values at a pixel are I₁, I₂ and I₃, their sectioned signal is proportional to

$$
\sqrt{(I_1-I_2)^2+(I_1-I_3)^2+(I_2-I_3)^2}.
$$

For a uniform fluorescent sheet in focus, the stripes produce a clear modulation in the image. Move the sheet away from the focus and the image blurs. Even if the illumination stripes retain their contrast in the sample, less modulation reaches the camera. The differences between the three images become small.

The reconstruction in Figure 4 is linear in the object, so it has an effective OTF. Extracting a modulation amplitude involves a nonlinear operation on the recorded images [8], for which a single OTF cannot describe the reconstruction. In both cases the fluorescence excitation itself can be linear. We obtain a section from a few camera exposures rather than scanning a spot.

In the linear frequency-recovery example, the transverse illumination shifts frequencies sideways but not axially, so the maximum axial frequency is the same as in widefield imaging. Three-dimensional structured illumination can go further by using illumination patterns that also vary in the axial direction [3].

## Slicing with light

![Table](Table(1).png)
> Caption: **Table.** Three different ways of using multiplication to make otherwise inaccessible spatial frequencies measurable. In confocal and two-photon microscopy the effective PSFs are multiplied; in structured illumination the object is multiplied by a selected illumination pattern. Image by author.
> Alt text: Three rows compare confocal microscopy, which multiplies illumination by detection sensitivity; two-photon microscopy, which squares the illumination; and structured illumination, which multiplies the object by an illumination pattern. The readouts are spot scanning, focus scanning and phase-shifted camera exposures, respectively.

Look again at the kidney tissue at the top of the article. The blurred half contains light from the plane in focus, but also from every other depth. Widefield imaging cannot fully separate them, because some of the information about depth is lost when the light forms an image.

By multiplying before we measure, or by making the microscope's response itself a product, we give the microscope access to spatial frequencies it could not otherwise transfer. We can then move the focus through a specimen and obtain slices without cutting it. With suitable fluorescent labels and care to limit damage from illumination, we can even watch structures change inside living cells.

Thank you for reading, please leave a comment, and do not forget to subscribe.

## References

1. J.-A. Conchello and J. W. Lichtman, *Optical sectioning microscopy*, Nature Methods **2**, 920–931 (2005). https://doi.org/10.1038/nmeth815

2. C. J. R. Sheppard, M. Castello, G. Tortarolo, A. Zunino, E. Slenders, P. Bianchini, G. Vicidomini and A. Diaspro, *Background rejection in two-photon fluorescence image scanning microscopy*, Photonics **10**, 601 (2023). https://doi.org/10.3390/photonics10050601

3. M. G. L. Gustafsson, L. Shao, P. M. Carlton, C. J. R. Wang, I. N. Golubovskaya, W. Z. Cande, D. A. Agard and J. W. Sedat, *Three-dimensional resolution doubling in wide-field fluorescence microscopy by structured illumination*, Biophysical Journal **94**, 4957–4970 (2008). https://doi.org/10.1529/biophysj.107.120345

4. O. Nakamura and S. Kawata, *Three-dimensional transfer-function analysis of the tomographic capability of a confocal fluorescence microscope*, Journal of the Optical Society of America A **7**, 522–526 (1990). https://doi.org/10.1364/JOSAA.7.000522

5. W. Denk, J. H. Strickler and W. W. Webb, *Two-photon laser scanning fluorescence microscopy*, Science **248**, 73–76 (1990). https://doi.org/10.1126/science.2321027

6. R. K. P. Benninger and D. W. Piston, *Two-photon excitation microscopy for the study of living cells and tissues*, Current Protocols in Cell Biology, Unit 4.11 (2013). https://doi.org/10.1002/0471143030.cb0411s59

7. M. A. A. Neil, R. Juškaitis and T. Wilson, *Method of obtaining optical sectioning by using structured light in a conventional microscope*, Optics Letters **22**, 1905–1907 (1997). https://doi.org/10.1364/OL.22.001905

8. K. O'Holleran and M. Shaw, *Optimized approaches for optical sectioning and resolution enhancement in 2D structured illumination microscopy*, Biomedical Optics Express **5**, 2580–2590 (2014). https://doi.org/10.1364/BOE.5.002580

<!--
Gate B review notes (not article prose):
- Figures and numerical model results are from the supplied v8 outline and revised renderings. Its stated independent numerical checks (30%, 8%, 0.7 µm) have not been independently rerun here.
- The axial support limits and the selected frequency pairs were checked separately from the supplied image scripts using the spherical-cap geometry: at 500 nm, 1.513 and 3.026 µm⁻¹ for conventional and matched confocal imaging; at 400 nm conventional and 800 nm two-photon, 1.891 µm⁻¹. This is a geometric derivation, not an experimental comparison or a claim that identical cutoff implies identical resolution.
- All seven relative figure paths exist beside this Markdown file in the working copy. All seven displayed equations passed Matplotlib mathtext parsing.
- Dataset attribution and CC0 status are documented at https://scikit-image.org/docs/0.23.x/api/skimage.data.html#skimage.data.kidney. The actual processing history of the supplied feature image follows the author's outline and has not been independently reproduced.
- The figure paths use the exact current attachment filenames, including parenthesised suffixes. The actual Medium/WordPress import script was not supplied, so its parser has not been tested.
-->
