<!--
ARTICLE — MEDIUM PUBLISHING METADATA (not article prose)
Status: DRAFT — HUMAN REVIEW / not approved / not published
Revision: 2026-12-21 — first full prose draft from revised outline (article_outline_revised.md)

Medium title: The Math Behind Seeing Depth
Medium subtitle: How viewing a lens as a spatial frequency filter reveals why we need transverse structure to resolve depth
Medium topics (choose up to five):
  - Optics
  - Imaging
  - Fourier optics
  - Depth perception
SEO title: The Math Behind Seeing Depth
SEO description: How a lens acts as a spatial frequency filter, and why depth needs transverse structure and two viewpoints.
Suggested preview title: The Math Behind Seeing Depth
Suggested preview subtitle: Why changing focus cannot tell us the shape of a featureless surface
Publication: Science Spectrum (select at publishing time, if approved)
Canonical URL: [leave blank unless an earlier original is the canonical source]
Featured image: figures/feature_slope.jpg
Featured-image caption: A ski slope under diffuse illumination.
Featured-image alt text: A ski slope under flat, cloudy light. Trees and piste markers are sharp; the snow shows no visible shading.
Featured-image source: Photograph by author (per outline). FILE NOT YET PRESENT in figures/ — must be supplied before this package is ready.
Suggested excerpt: On a cloudy day the snow loses its shape before it loses its brightness. A simple lens model shows why changing focus cannot bring the bumps back.

Open items for the author (not for publication):
- feature_slope.jpg is referenced but missing from figures/.
- Reference 1 second link (ApJ 1921) and references 3 and 4 need source verification.
- Figure 2 caption describes the final frame of the animation; confirm wording after review.
- Notation: K_x and K_z are written as italic Kₓ and Kᶻ in prose; Unicode has no subscript z. Confirm convention.
- MathText rendering of display blocks is not yet tested with the actual importer.
-->

# The Math Behind Seeing Depth
### How viewing a lens as a spatial frequency filter reveals why we need transverse structure to resolve depth

![A ski slope under diffuse illumination](figures/feature_slope.jpg)
> Caption: A ski slope under diffuse illumination.
> Alt text: A ski slope under flat, cloudy light. Trees and piste markers are sharp, but the snow shows no visible shading.
> Source: Photograph by author.

## Where Did the Bumps Go?

Last December i was snowboarding in the Austrian Alps. Good snow, but not so much sunshine. I had the experience many skiers have: at a certain moment he depth perception disappears, and while the snow i  perfectly visible you lose the ability to estimate distances. This reminded me of the math behind this effect, which is already visible for one lens. So, in this post we ask what can a single lens can reveal about the shape of a surface. When can we see this shape, and when not?

Human depth vision depends to a large extend on seeing with two eyes, so the effect for one lens does not completely describe what happens on a ski slope. The fact that certain depth information is fundamenallu inaccessible remains valid however, and one should understand the single lens case before exploring the more complex binocular system.


## Why Is a Point Longer Than It Is Wide?

Start with treating light as a bunch of rays. Rays from a point source pass through a lens and meet at the image. For a perfect lens all rays cross at the same point. However, light is a wave, and a wave spreads around that point. The image of one tiny emitter, recorded through focus, is the point spread function (PSF), shown in Figure 1.

The size of the point is determined by the wavelength of the light, and the angle at which the rays converge (the numerical aperture, NA). Double the numerical aperture and the spot becomes half as wide across. Along the optical axis it becomes a quarter as long. [2, 3] That asymmetry is the first clue that the lens does not treat the lateral and the longitudinal direction alike.

For resultion the size of the point is a good indicator. Lateral features smaller than this point will be difficult (or impossible to see), while larger structue should be visible. In the longitudinal direction the situation is more interesting, and teh longitudinal size of the point spread function does not indicate that we can see structure of that size.

![Ray diagrams and intensity PSFs for two aperture sizes](figures/01_psf.png)
> Caption: **Figure 1.** Ray diagrams (left) and intensity PSFs (right) for NA = 0.1 and NA = 0.2. Doubling the NA halves the transverse width of the spot and quarters its extent along *z*.
> Alt text: Two rows. Left: ray fans converging to a point through an aperture, with the NA = 0.2 fan wider. Right: intensity PSF maps in the *x*–*z* plane, showing a long, thin blue spot at NA = 0.1 and a much shorter, more compact spot at NA = 0.2.
> Source: Image by author.

## How Much of a Lens Do We Really Need?

Let;s first take as an object a single sinusoidal pattern. Imagine a transparent block in which the density of fluorescent atoms varies smoothly from one bright band to the next, with the bands running through the whole block. This object we image through our lens. Which parts of the lens does the image need in order to reproduce that modulation? It turns out that we can cover the lens except for two tiny holes which do all the work for thsi specific pattern.

Zoom in on one single atom. Light from it can reach a given screen position through either hole, and the two paths interfere to give fringes. A second atom sits elsewhere in the object. Its fringes have the same period but a different phase. Choose the displacement so that its pattern is shifted by half a fringe period, and turn both atoms on. Each atom contributes its own fringe pattern, and the screen receives the sum of the intensities. Where one pattern is bright, the other is dark. The total is flat (Figure 2). If we shift the second atom such that it its pattern is shifted by a full fringe period the intensities in the image add us to a brighter pattern. For every two holes in the lens aperture there is a pattern of fluorescent atoms such that the contributions from the individual atoms reinforce, or (the othr way round): for each sinusoidal object there are two points in the lens aperture that transmit the pattern.

Note that we speak about incoherent objects. The atoms do not need a fixed phase relationship, because they emit independently. Each contributes its own fringe pattern, and the screen receives the sum of the intensities. There is no inteference between the light emitted by the individual atoms. We can add the intensities.

![Two independent atoms and the sum of their fringe patterns](figures/02_two_atoms.gif)
> Caption: **Figure 2.** Two independent emitters seen through two holes. A: the first atom's fringes. B: the second atom's fringes, shifted by half a period. C: the sum of the intensities. The animation runs from full fringes to a flat screen as the second pattern is added.
> Alt text: Three panels. A and B show a magnified emitter, a pupil with two holes, a screen with horizontal fringes, and a line intensity profile. C shows the two emitters together; the summed screen is uniform in its final frame.
> Source: Image by author.

Maybe you recognize the ideas from an earlier post. The same idea behind incoherent imaging gave astronomers a way to measure stars. In 1920, on Mount Wilson, Michelson and Pease varied the separation of their light collectors until the fringes from a star disappeared. They inferred its angular diameter from that separation, and the star was Betelgeuse. [1]

## What Happens When We Slide Both Holes Sideways?

Return to the continuous fluorescent pattern. Take bands parallel to the optical axis and a centred pair of holes, and choose the hole separation to match the band spacing. The contributions from different depths reinforce one another.

Now shift both holes sideways together. The fringe spacing stays the same, but the contributions from successive depths shift relative to each other, and the modulation washes out (Figure 3B). Tilt the bands by the right amount, and the modulation returns (Figure 3C).

![Centred holes, displaced holes, and a tilted fluorescent pattern](figures/03_centred_shifted_tilted.png)
> Caption: **Figure 3.** A: with the holes centred, the layers reinforce the same fringes. B: sliding both holes sideways washes out the modulation. C: with the holes left where they are in B, tilting the fluorescent bands brings the modulation back.
> Alt text: Three rows, each showing a band pattern, a pupil with two marked holes, a screen, and an intensity profile. A shows a strong oscillating profile, B a flat one, and C an oscillating profile again with the bands tilted.
> Source: Image by author.

Read Figure 3 backwards. The band spacing tells us how far apart the holes must be, and the tilt tells us where the midpoint must go. Call the separation *B* and the midpoint offset *u*. The pupil is a distance *L* away, and *k*₀ = 2π/*λ* is the wavenumber in air. For a pattern with phase *K*ₓ*x* + *K*ᶻ*z*, the matching pair satisfies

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

Reverse the question. Given a pattern, where must the two holes be? The same two equations give the answer:

$$
B=\frac{L K_x}{k_0},\qquad u=-L\frac{K_z}{K_x}.
$$

For a nonzero transverse frequency in this two-dimensional model, the pair is unique apart from exchanging the holes. Now open the full lens. Every possible pair contributes. But the pair we need may not lie inside the lens.

Increase the transverse frequency at fixed tilt. The midpoint stays put while the holes move apart. Once one hole would have to sit outside the aperture, the lens can no longer transmit that modulation (Figure 4).

![Required pupil locations at increasing spatial frequency](figures/04_spatial_filter.gif)
> Caption: **Figure 4.** Finer bands require a wider separation. The orange marks show the pair needed within the open lens. Once the required pair no longer fits, the screen still lights up, but the bands disappear.
> Alt text: Three panels per frame: a tilted band pattern, a pupil with two marked holes, and a screen with an intensity profile. In the frame shown, the required pair fits and the screen shows bands.
> Source: Image by author.

Any brightness distribution can be built from sinusoids, and the lens now gives a test for each one. The lens is a spatial frequency filter.

## How Far Can We Go in Each Direction?

Draw the spatial frequency vector perpendicular to the bands. Let *θ* be the angle of the bands from the optical axis, so *K*ₓ = *K* cos *θ* and *K*ᶻ = −*K* sin *θ*. Fix the angle and increase *K*. The required pair moves outward along a radial line until it no longer fits in a pupil of radius *R*. With NA ≃ *R*/*L*, the required offset is |*u*| = *L*|tan *θ*|, and the largest separation that still fits is *B*max = 2(*R* − |*u*|).

$$
|u|=L|\tan\theta|,\qquad B_{\max}=2(R-|u|),
$$

$$
K_{\max}(\theta)=\frac{2k_0}{\cos\theta}\left(\frac{R}{L}-|\tan\theta|\right),\qquad |\tan\theta|\leq R/L.
$$

Rotate the bands and keep each radial line. Include the opposite frequency for every real sinusoid, and two lobes emerge (Figure 5). Figure 1 and Figure 5 describe the same lens in two different languages. Figure 1 shows the spot in space, while the lobes show which spatial frequencies pass. The support of the lobes tells us which patterns get through, and the optical transfer function (OTF) tells us how their contrast and phase change. [2, 3]

![Radial construction of the two lobes from the available baseline](figures/05_polar_lobes.gif)
> Caption: **Figure 5.** Radial construction of the passband in the *K*ₓ–*K*ᶻ plane. Each direction gets its own line. The greatest reach along *K*ᶻ occurs when one hole is at the centre and the other at the rim.
> Alt text: A pupil with two holes on the left and a *K*ₓ–*K*ᶻ plot on the right. The plot shows the passband building up as the hole positions change, first at zero separation and then at larger separations.
> Source: Image by author.

With no tilt, even the longest vector has no longitudinal component. At the largest tilt, there is no room left for a baseline. Where is the best compromise? Find it without calculus:

$$
|K_z|_{\max\,\mathrm{at}\,u}=\frac{2k_0}{L^2}|u|(R-|u|).
$$

The two factors, |*u*| and *R* − |*u*|, sum to *R*. Their product is greatest when each equals *R*/2. At that point *B* = *R*, not the full diameter 2*R*. The result is the second reveal. The finest longitudinal period the lens can transmit occurs at half the transverse cutoff. Neither the coarsest nor the finest transverse structure gets us there.

$$
K_{x,\mathrm{opt}}=k_0\mathrm{NA},\qquad K_{x,\max}=2k_0\mathrm{NA},\qquad |K_z|_{\max}=\frac{1}{2}k_0\mathrm{NA}^2.
$$

Return to Figure 1 for the square. *K*ₓ depends on *B* alone, but *K*ᶻ depends on the product *Bu*. Double the pupil radius at fixed *L*, and *K*ₓ doubles while *K*ᶻ quadruples. Both *B* and *u* scale with *R*, so their product scales with *R*². That is where the square in NA² comes from.

On equal scales the lobes are thin. The ratio of axial to transverse cutoffs is NA/4. At high NA the small-angle approximation breaks down, so use the full angular geometry instead of extrapolating these parabolas. Keep cutoff periods separate from PSF widths and from the precision of a depth estimate, because they are different quantities.

## What Would the Lens Make of This?

Predict the result before showing it. Compare patterns of the same period at different orientations, then patterns of different periods at the same orientation. Finish with a Siemens star in the *x*–*z* plane. Figure 6 shows the object, its spectrum with the passband overlaid, and a calculated slice through the focus stack.

![Test patterns before and after widefield imaging](figures/06_filtered_patterns.png)
> Caption: **Figure 6.** The same spacing can survive in one orientation and disappear in another. The right-hand column shows a slice through a stack of images taken at different focus settings. On the star, look for detail that disappears even where neighbouring spokes are still easy to distinguish.
> Alt text: A grid of three columns. Left: object patterns (sinusoids at several orientations and a Siemens star). Middle: spectra in the *K*ₓ–*K*ᶻ plane with the passband outline. Right: focus-stack slices, where only some orientations survive.
> Source: Image by author.

The missing cone explains the rest. Rotating the two-lobed support about the optical axis in three dimensions shows which spatial frequencies never reach the image. [3, 4]

## Could We Locate a Featureless Plane?

Return to the opening question. Move an infinitely wide, uniformly fluorescent plane through focus. Each point of the plane spreads differently, but neighbouring points fill in what each one loses. In the ideal model the image stays uniform at the same brightness at every focus setting. Changing focus therefore gives no information about where the plane is.

## But I Have Two Eyes

The obvious objection is that I do not ski down a mountain by bringing one bump after another into focus. Two eyes judge depth from the relative displacement of a feature in their images, even when both images are sharp.

Recall Figure 3. Michelson and Pease changed the separation of the holes, and we slid both holes together. Now slide the whole pupil, carrying every pair with it. The two eyes sit on opposite sides of the centre line, so their pupils are displaced in opposite directions. Each eye forms its own image.

At one focus setting, each transverse frequency receives contributions from a vertical slice through its lobe. For a small pupil centred at *c*, that slice is narrow and centred near *K*ᶻ = −*K*ₓ*c*/*L*. Neither eye needs to scan focus.

Picture a streak on a thin surface. At a given *K*ₓ, its spectrum extends along *K*ᶻ. Moving the surface in depth changes the phase along that line. The two eyes sample different parts of it, so the streak shifts between their images. That shift is disparity (Figure 7).

![Single pupil and binocular frequency supports](figures/07_crossed_lobes.png)
> Caption: **Figure 7.** A nonzero horizontal frequency *K*ₓ is fixed in each panel. The eye baseline separates the two samples along the vertical *K*ᶻ direction by much more than either pupil's own spread. At *K*ₓ = 0 the separation vanishes. The axial scale and lobe thickness are exaggerated.
> Alt text: Two panels in the *K*ₓ–*K*ᶻ plane. Left: a single pupil's lobe, centred on the horizontal axis. Right: the two eyes' lobes, offset vertically in opposite directions, with a vertical arrow marking the separation of the two sample points at a fixed *K*ₓ.
> Source: Image by author.

The scale is small but not negligible. At 20 m, eyes 65 mm apart view the streak from directions about 3.25 milliradians apart. A 3 mm pupil spans only 0.15 milliradians. A change in depth can shift the two images noticeably relative to one another while barely changing the blur in either.

Pick one feature to follow. A dark streak across the snow appears in slightly different positions in the two images. Remove the streak, the shading and every visible edge. Which point in one image corresponds to which point in the other? The lens gives the answer in one sentence: we no longer need to change focus to judge depth, but we still need something to match.

## Back on the Slopes

Return to the same bump. In direct sunlight, a change in slope changes the brightness of the snow and may cast a shadow. Under diffuse light, that contrast can nearly vanish. The trees and piste markers remain sharp.

The cloud changes the illumination, not the optical filter. Shading reveals shape, and visible texture gives the eyes features to match. The lens experiment shows why changing focus cannot recover the position of an ideal uniform plane. Neither the lens nor its focus can supply what the surface does not show.

I could see the snow all along. What I couldn't see was its shape.

## References

1. A. A. Michelson and F. G. Pease (1921). [Measurement of the Diameter of Alpha-Orionis by the Interferometer](https://doi.org/10.1073/pnas.7.5.143). *PNAS*, 7, 143–146. [Longer account with the instrument and fringe visibility analysis](https://adsabs.harvard.edu/pdf/1921ApJ....53..249M).
2. J. W. Goodman. *Introduction to Fourier Optics*, 4th ed. W. H. Freeman. See the treatment of frequency analysis of optical imaging systems, incoherent imaging and pupil autocorrelation.
3. C. W. McCutchen (1964). [Generalized Aperture and the Three-Dimensional Diffraction Image](https://doi.org/10.1364/JOSA.54.000240). *Journal of the Optical Society of America*, 54, 240–244. The generalized aperture describes the amplitude PSF; squaring its magnitude leads to pairwise differences for the intensity OTF.
4. [High-Resolution Solid Modeling of Biological Samples Imaged with 3D Fluorescence Microscopy](https://pmc.ncbi.nlm.nih.gov/articles/PMC3251964/). See the discussion of the missing cone in widefield microscopy.
