# The Math Behind Seeing Depth — Inspired by a Cloudy Day on the Slopes

*How viewing a lens as a spatial frequency filter reveals why we need transverse structure to resolve depth.*

![A ski slope under diffuse illumination](figures/feature_slope.jpg)

*The trees are still there. So are the piste markers. But is that a bump or a dip?*

## Where Did the Bumps Go?

- Open with a personal moment on the slopes. Describe what you could still see when the sun went behind the clouds, and what you could no longer judge.
- Shadows help us read the snow. At skiing distances, changing focus tells us little about the bumps. Use the experience to ask a narrower question about what a single lens can reveal. Suppose we could change the focus of a perfect lens and take as many pictures as we liked. Could we locate a perfectly featureless surface that way?
- Take the question indoors. Replace reflected sunlight with fluorescence so we can control the brightness of the object independently of its illumination.

## Why Is a Point Longer Than It Is Wide?

- Start with the familiar ray diagram. Then put a wave through the same lens. Introduce the point spread function (PSF) as the image of one tiny emitter recorded through focus.
- Double the numerical aperture. Why does the spot get twice as narrow but four times as short? Leave the question open. [2, 3]

![Ray diagrams and intensity PSFs for two aperture sizes](figures/01_psf.png)

*Figure 1. The rays meet at a point. The light spreads around it. Doubling the numerical aperture approximately halves the transverse width of the spot and quarters its longitudinal extent in the small-angle limit.*

## How Much of a Lens Do We Really Need?

- Instead of imaging a point, try imaging a single sinusoidal pattern. Imagine a transparent block in which the density of fluorescent atoms varies smoothly from one bright band to the next. The bands extend through the block.
- Ask which parts of the lens are essential to reproduce the modulation. Cover the lens except for two tiny holes. Why should that work at all if the atoms emit independently?

## Two Atoms and a Distant Star

- Zoom in on one atom. Light from that atom can reach the same screen position through either hole. The two paths give rise to fringes.
- Move to a second atom. Its fringes have the same period but a different phase. Choose a displacement of half a fringe period in the image. Turn both atoms on.
- **First reveal:** The fields from different atoms need no fixed phase relationship. Each atom contributes its own interference pattern. We add the intensities, and their modulations can cancel.

![Two independent atoms and the sum of their fringe patterns](figures/02_two_atoms.gif)

*Figure 2. Each atom on its own produces fringes. With both atoms emitting, the bright bands of one pattern fill the dark bands of the other. The screen receives twice the mean intensity of one atom, yet the fringes disappear.*

- Brief detour to Mount Wilson in 1920. Michelson and Pease inferred the angular diameter of Betelgeuse from the disappearance of fringes. They varied the separation of the light collectors. [1]

## What Happens When We Slide Both Holes Sideways?

- Return to the continuous fluorescent pattern. Start with bands parallel to the optical axis and a centred pair of holes. Choose the separation to match the transverse period.
- Shift both holes together. The fringe spacing stays the same, but the contributions from successive depths now shift relative to each other. Tilt the bands until the shifts are compensated.

![Centred holes, displaced holes, and a tilted fluorescent pattern](figures/03_centred_shifted_tilted.png)

*Figure 3. A: With the holes centred, successive layers reinforce the same fringes. B: Slide both holes sideways and the modulation washes out. C: Leave the holes exactly where they are and tilt the fluorescent bands. The modulation returns.*

- Read Figure 3 backwards. The spacing of the bands tells us how far apart the holes must be. Their tilt tells us where to put the midpoint.
- Call the separation *B* and the midpoint offset *u*. The pupil is a distance *L* away; *k*₀ = 2π/*λ* in air. For a pattern with phase *K*ₓ*x* + *K*ᶻ*z*, the matching pair satisfies

$$
K_x=k_0\frac{B}{L},\qquad K_z=-k_0\frac{Bu}{L^2}.
$$

> **Optional sidebar: Where do the two equations come from?**
>
> Take *x* across the object and *z* towards the lens. For an emitter at (*x*, *z*), the distances to the holes at *u* ± *B*/2 are approximately *L* − *z* + (*u* ± *B*/2 − *x*)²/[2(*L* − *z*)].
>
> Subtract the two distances. The difference is *B*(*u* − *x*)/(*L* − *z*). The lens compensates the reference difference *Bu*/*L*.
>
> Multiply the remainder by *k*₀ and keep only terms linear in *x* and *z*. The phase left over is −*k*₀*Bx*/*L* + *k*₀*Buz*/*L*². Matching it to the negative of the pattern phase gives the two equations above.

## The Light Gets Through. The Pattern Doesn't.

- Reverse the question. Given the pattern, where must the two holes be?

$$
B=\frac{L K_x}{k_0},\qquad u=-L\frac{K_z}{K_x}.
$$

- For a nonzero transverse frequency in this two-dimensional model, the pair is unique apart from exchanging the holes. Open the full lens: every possible pair now contributes. But the pair we need may not be there.
- Increase the frequency at fixed tilt. The midpoint stays put while the holes move apart. Once one would have to lie outside the aperture, the lens can no longer transmit that modulation.

![Required pupil locations at increasing spatial frequency](figures/04_spatial_filter.gif)

*Figure 4. Finer bands require a wider separation. The orange marks identify the pair needed within the open lens. Once the required pair no longer fits, the screen still lights up, but the bands disappear.*

- Introduce Fourier decomposition here. Any brightness distribution can be built from sinusoidal patterns. We now have a test for each one. The lens is a spatial frequency filter.

## How Far Can We Go in Each Direction?

- Draw a spatial frequency vector perpendicular to the bands. Let *θ* be the signed angle of the bands from the optical axis, so *K*ₓ = *K* cos *θ* and *K*ᶻ = −*K* sin *θ* for the chosen half-plane.
- Fix the angle and increase *K*. Trace a radial line from the origin until the required pair just fits. For pupil radius *R* and NA ≃ *R*/*L*,

$$
|u|=L|\tan\theta|,\qquad B_{\max}=2(R-|u|),
$$

$$
K_{\max}(\theta)=\frac{2k_0}{\cos\theta}\left(\frac RL-|\tan\theta|\right),\qquad |\tan\theta|\le R/L.
$$

- Rotate the bands, retaining each radial line. Include the opposite frequency for every real sinusoid. Watch two lobes emerge. Imagine recording one image at each focus setting and stacking them in order. The Fourier transform of the point spread function in that stack is the optical transfer function (OTF). Figure 1 and Figure 5 describe the same lens in two different languages. Its support tells us which patterns can pass; its value tells us how their contrast and phase change. [2, 3]

![Radial construction of the two lobes from the available baseline](figures/05_polar_lobes.gif)

*Figure 5. Each direction gets a line of its own. Tilting the bands increases the fraction of the spatial frequency directed along the optical axis, but shortens the longest vector the aperture can accommodate. The greatest reach along Kᶻ occurs when one hole is at the centre and the other at the rim.*

- With no tilt, even the longest vector has no longitudinal component. At the largest tilt, there is no room left for a baseline. Find the optimum without calculus:

$$
|K_z|_{\max\,\mathrm{at}\,u}=\frac{2k_0}{L^2}|u|(R-|u|).
$$

- The two factors sum to *R*. Their product is greatest when each equals *R*/2. Thus *B* = *R* rather than the full diameter 2*R*.
- **Second reveal:** The finest longitudinal period the lens can transmit occurs at half the transverse cutoff. Neither the coarsest nor the finest transverse structure gets us there.

$$
K_{x,\mathrm{opt}}=k_0\mathrm{NA},\qquad K_{x,\max}=2k_0\mathrm{NA},\qquad |K_z|_{\max}=\frac{1}{2}k_0\mathrm{NA}^2.
$$

- Return to Figure 1. *K*ₓ depends on *B* alone, but *K*ᶻ depends on the product *Bu*. Double the pupil radius at fixed *L* and *K*ₓ doubles, but *K*ᶻ quadruples. That is where the square in NA² comes from: both *B* and *u* scale with *R*, so their product scales with *R*².
- On equal scales, the lobes are thin: the ratio of axial to transverse cutoffs is NA/4. At high NA the small-angle approximation breaks down; use the full angular geometry rather than extrapolating these parabolas. Distinguish cutoff periods from PSF widths and from the precision of a depth estimate.

## What Would the Lens Make of This?

- Predict the result before showing it. Compare patterns of the same period at different orientations, then different periods at the same orientation. Finish with a Siemens star in the *x*, *z* plane.
- Show object, spectrum with the passband overlaid, and calculated through-focus image. Explain the missing cone by rotating the two-lobed support about the optical axis in three dimensions. [3, 4]

![Test patterns before and after widefield imaging](figures/06_filtered_patterns.png)

*Figure 6. The same spacing can survive in one orientation and disappear in another. The right-hand column shows a slice through a stack of images taken at different focus settings. On the star, look for detail that disappears even where neighbouring spokes are still easy to distinguish.*

### Could We Locate a Featureless Plane?

- Return to the opening question. Move an infinitely wide, uniformly fluorescent plane through focus. Every point spreads differently, but neighbouring points fill in what each loses. The image stays uniform at the same brightness in the ideal model.

## But I Have Two Eyes

- Raise the obvious objection: *I don’t ski down a mountain by bringing one bump after another into focus.* Two eyes can judge depth from the relative displacement of a feature in their images, even when both images are sharp.
- Recall Figure 3. Michelson and Pease changed the separation. We slid both holes together. Now slide the *whole pupil*, carrying every pair with it. The two eyes do this in opposite directions relative to the centre line. Each eye forms its own image.
- **From a stack to a single image:** At one focus setting, each transverse frequency receives contributions from a vertical slice through its lobe. For a small pupil centred at *c*, that slice is narrow, centred near *K*ᶻ = −*K*ₓ*c*/*L*. Neither eye needs to scan focus.
- Picture a streak on a thin surface. At a given *K*ₓ its spectrum extends along *K*ᶻ. Moving the surface in depth changes the phase along that line. The eyes sample different parts of it, so the streak shifts between their images. That shift is disparity.

![Single pupil and binocular frequency supports](figures/07_crossed_lobes.png)

*Figure 7. Pick a nonzero horizontal frequency Kₓ. The eye baseline separates the two samples along the vertical Kᶻ direction by much more than either pupil’s own spread. At Kₓ = 0 the separation vanishes. The axial scale and lobe thickness are exaggerated.*

- Give the scale in one sentence: at 20 m, eyes 65 mm apart view the streak from directions about 3.25 milliradians apart, whereas a 3 mm pupil spans only 0.15 milliradians. A change in depth can shift the two images noticeably relative to one another while barely changing the blur in either.
- Give the reader one feature to follow: a dark streak across the snow appears in slightly different positions in the two images. Remove the streak, the shading and every visible edge. Which point in one image corresponds to which point in the other?
- Conclude the comparison in one sentence: *We no longer need to change focus to judge depth, but we still need something to match.*

## Back on the Slopes

- Return to the same bump. In direct sunlight, a change in slope changes the brightness of the snow and may cast a shadow. Under diffuse light, that contrast can nearly vanish. The trees and piste markers remain sharp.
- Distinguish the effects: the cloud changes the illumination, not the optical filter. Shading itself reveals shape, and visible texture also gives the eyes features to match. The lens experiment shows why changing focus cannot recover the position of an ideal uniform plane.
- Close on the next patch of textured snow or a shadow that suddenly makes a bump visible. Suggested last line: *I could see the snow all along. What I couldn't see was its shape.*

## References and Further Reading

1. A. A. Michelson and F. G. Pease (1921). [Measurement of the Diameter of Alpha-Orionis by the Interferometer](https://doi.org/10.1073/pnas.7.5.143). *PNAS*, 7, 143–146. [Longer account with the instrument and fringe visibility analysis](https://adsabs.harvard.edu/pdf/1921ApJ....53..249M).
2. J. W. Goodman. *Introduction to Fourier Optics*, 4th ed. W. H. Freeman. See the treatment of frequency analysis of optical imaging systems, incoherent imaging and pupil autocorrelation.
3. C. W. McCutchen (1964). [Generalized Aperture and the Three-Dimensional Diffraction Image](https://doi.org/10.1364/JOSA.54.000240). *Journal of the Optical Society of America*, 54, 240–244. The generalized aperture describes the amplitude PSF; squaring its magnitude leads to pairwise differences for the intensity OTF.
4. [High-Resolution Solid Modeling of Biological Samples Imaged with 3D Fluorescence Microscopy](https://pmc.ncbi.nlm.nih.gov/articles/PMC3251964/). See the discussion of the missing cone in widefield microscopy.

---

## Production Notes — Not for Publication

- Feature photograph supplied by author. All figure paths are placeholders. Dark background, smooth blue fluorescence, orange pupil locations, green selected frequency vectors. Use *x* vertically and *z* horizontally in real space; label the frequency axes explicitly.
- Figures 2–4: fixed object–aperture–screen geometry. Show a continuous sinusoidal density, never a pixel grid. In Figure 2 isolate individual emitters in a magnified inset. Put the intensity curve immediately beside the screen and derive both from the same data. Keep exposure fixed within each comparison.
- Figure 3: choose the finite block depth so the mismatched phases in B span a full cycle. Keep the same transverse frequency throughout. In C change only the slope, not the pupil. Finite windows otherwise leave residual contrast.
- Figure 5: use equal frequency-axis scales for the polar construction. Label any later axial magnification. Draw the rays from the origin, not a cloud of sampled hole pairs.
- Figure 6: use a physically weighted OTF, not a binary mask or Gaussian blur. For a circular pupil use a meridional section of the 3D OTF for an object invariant in the omitted transverse direction. The support matches the simplified model; weights differ. A real circular pupil generally admits a family of pairs, not one unique pair.
- Figure 7: use identical pupil diameters and frequency scales across panels. Take *x* along the eye baseline. For pupils centred at ±*D*/2, shear the original support by ∓*DK*ₓ/(2*L*) in *K*ᶻ. Plot only within-pupil pairs; the eyes do not interfere optically. The lobes show optical support, not a stereo matching algorithm. Label *K*ₓ horizontal and *K*ᶻ vertical. Mark a fixed *K*ₓ and both intersections. Use one inline centre-slope relation, no phase plot. For the example, each centre slope has magnitude 0.001625. The pupil half-width in slope is (*R*/*L*)(1 − |*K*ₓ|/*K*ₓ,max), or 0.0000375 at half cutoff. The ratio of axial to lateral cutoffs for the unsheared lobe is 0.00001875; this is not its local slope. Label any extra widening separately.
- Model throughout: scalar, narrowband, aberration-free, paraxial widefield imaging in air, locally shift invariant. The optimum concerns accessible axial bandwidth, not maximum contrast at the cutoff.
