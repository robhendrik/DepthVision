<!--
ARTICLE — MEDIUM PUBLISHING METADATA (not article prose)
Status: HUMAN REVIEW / not yet published
Revision: 2026-12-30 — publication copy: teaser feature, eye-rotation and small-disparity wording fixed, American spelling, Spectrally sentence removed.
Series: Depth Vision — Post 2 (Post 1: point spread function, optical transfer function and the missing cone)

Medium title: How We See Depth with Two Eyes — and How to Fool Them
Medium subtitle: The very assumptions that allow us to see in three dimensions also allow us to see three dimensions where there are none.
Medium topics (choose up to five):
  - Optics
  - Physics
  - Image Processing
  - Vision
  - Science
SEO title: [to complete by author]
SEO description: [to complete by author]
Suggested preview title: [to complete by author]
Suggested preview subtitle: [to complete by author]
Publication: Science Spectrum (select at publishing time, if approved)
Canonical URL:
Featured image: feature_mountain_nodots.png
TODO after Medium publication: add the link to Post 1 (point spread function, optical transfer function and the missing cone).
Featured-image caption: A random-dot autostereogram of a mountain, without fixation dots. It is the same pattern as Figure 5. Viewing instructions are with Figure 5.
Featured-image alt text: A dense black-and-white random-dot pattern filling a rectangle. At first glance it looks like noise.
Featured-image source: Image created by author using NumPy and Matplotlib (script F05_feature-nodots.py).
Suggested excerpt: [to complete by author]
-->

# How We See Depth with Two Eyes — and How to Fool Them
### The very assumptions that allow us to see in three dimensions also allow us to see three dimensions where there are none.

![Feature image](feature_mountain_nodots.png)
> Caption: A random-dot autostereogram of a mountain, without fixation dots. It is the same pattern as Figure 5. Viewing instructions are with Figure 5.
> Alt text: A dense black-and-white random-dot pattern filling a rectangle. At first glance it looks like noise.
> Source: Image created by author using NumPy and Matplotlib (script F05_feature-nodots.py).

## There Is a Mountain in This Picture

In the 1990s, a commercial craze put random-looking pictures on bookshelves. Look at them the right way and a three-dimensional scene floats behind the page. Many people never saw anything, and some suspected everyone else was pretending.

The picture above is one of those. It hides a mountain. You may need a few minutes of relaxed looking to find it. The same picture appears again in the experiment below, with the fixation dots and the viewing instructions.

What interests me is not that we can see something that is not there. It is that the visual assumptions that let us see depth in ordinary scenes can be exploited to build a scene that is not there. To understand that, we first need to take the second eye seriously.

## What One Eye Could Not See

In the previous article we treated a lens as a filter in spatial frequency. Decompose a three-dimensional object into sinusoidal modulations, and the imaging system transmits some of them and suppresses others. The optical transfer function tells us which. For a single eye, the important result is this: a modulation that varies only along the optical axis, with no lateral structure, is not transmitted at all. The region of frequency space the lens leaves empty is the missing cone.

Lateral structure changes the answer. Focus a microscope on a perfectly clean, transparent slide and you will struggle to find the plane of focus. Add a few dust particles and focusing becomes easy. The optics has not changed. The dust supplies lateral frequencies, and those frequencies let the instrument register axial position.

So far we have looked at the world with one eye. Most of us have two, and it seems that should help.

## Two Eyes, Two Filters

Place two eyes a distance *D* apart, and let the object lie around a reference plane at distance *L*. Define *x* as the horizontal direction, parallel to the line joining the eyes. Define *z* as the axial direction, positive away from the observer, with *z* = 0 at the reference plane. The half-angle of view is

$$
\tan\theta=\frac{D}{2L}
$$

Each eye views the object from a slightly different direction, so each eye is a filter with its own orientation in frequency space. Working in the paraxial approximation, and for an object that extends far along the axis, each eye transmits a wedge-shaped lobe in the lateral–axial frequency plane. The lobe is centered on a line through the origin. For the left eye the line is

$$
K_z=-K_x\tan\theta
$$

and for the right eye it is

$$
K_z=+K_x\tan\theta
$$

Figure 1 shows both lobes. The half-width of each lobe is proportional to the lateral frequency: it is *a* / *L* times |*K*ₓ|, where *a* is the pupil radius. So each lobe pinches to zero at *K*ₓ = 0. A purely axial modulation, with no lateral structure, is therefore not transmitted by either eye. This is the missing cone from the previous article.

The two lobes overlap only at the origin, provided the eyes are farther apart than the pupil is wide. That is the condition *D* > 2*a*. Our eyes meet it easily, since a pupil is a few millimeters across and the eyes are about 65 mm apart. The lobes are drawn eight times wider than their physical width so that they are visible. At physical scale they would be nearly indistinguishable from the lines.

![Figure 1](F01_two-filters.png)
> Caption: **Figure 1.** Each eye transmits a wedge-shaped lobe in the lateral–axial frequency plane, centered on a line through the origin. The left eye's lobe is blue and the right eye's is orange. Each lobe pinches to zero at zero lateral frequency, which is the missing cone. The lobes are drawn eight times wider than their physical width, with the dashed lines at the true centers. The lobes meet only at the origin.
> Alt text: A chart with lateral frequency on the horizontal axis and axial frequency on the vertical axis. Two shaded wedges meet at the origin. Each wedge widens away from the origin, and the blue wedge runs down to the right while the orange one runs up to the right. Black dots mark a frequency on the blue wedge and its conjugate on the opposite side.
> Source: Image created by author using Matplotlib (script F01_two-filters.py).

At first sight, this is promising. Together the two eyes sample more of the frequency plane than either eye alone.

## A Problem with Two Filters

Take a single three-dimensional modulation,

$$
O(x,z)=\cos(K_x x+K_z z)
$$

and choose its frequencies so that the left eye transmits it. The right eye sees a uniform field. Choose a frequency the right eye transmits, and the situation reverses. No single non-zero modulation reaches both eyes.

Now combine three facts. Every object decomposes into modulations. The optics is linear, so the image of a sum is the sum of the images. And no individual modulation carries binocular disparity. It follows that the superposition carries none either, and stereoscopic vision should be impossible.

It is not, of course. The argument fails at an assumption about the object. We have treated the object as an arbitrary three-dimensional volume, and we have paid little attention to what we normally look at.

## We Usually Look at Surfaces

So far the modulation extends through all three dimensions. Most of the light reaching our eyes, however, comes from surfaces: a page, a brick wall, a snow-covered slope. Confine the modulation to a layer and see what happens to its spectrum.

As the layer gets thinner, the range of axial frequencies it contains widens in inverse proportion to its thickness, which I write as the standard deviation *σ* of the envelope:

$$
\Delta K_z\sim\frac{1}{\sigma_z}
$$

Figure 2 shows three objects, from a broad modulation to a thin surface. Each row follows the same object through its spectrum to the two eyes. The broad modulation sends nearly all its axial power to the left eye. As the modulation is confined, its spectrum spreads along the axis, and the right eye starts to collect some of it. For the thin surface, the spectrum is a vertical line, and the two eyes share the power equally.

![Figure 2](F02_volume-to-surface.png)
> Caption: **Figure 2.** Three objects of decreasing axial extent, from top to bottom. Columns: the object in the lateral–axial plane, its Fourier plane with the eye passbands, and the image each eye receives. The numbers are each eye's share of the object's axial power, normalized so the two shares sum to one. The viewing tilt is exaggerated, with tan θ = 0.35 instead of 0.081, so the stripes are visible.
> Alt text: Three rows, each with four panels. Top row: a sharply tilted stripe pattern whose spectrum is two isolated points, and a left-eye image with strong stripes and a right-eye image of uniform gray. Middle row: a weakly tilted, fading pattern whose spectrum is broadened along the axis; the left-eye stripes are strong and the right-eye stripes are faint. Bottom row: a thin horizontal band of stripes whose spectrum is a vertical line, with equal stripes in both eyes.
> Source: Image created by author using Matplotlib (script F02_volume-to-surface.py).

![Figure 3](F03_depth-from-phase.png)
> Caption: **Figure 3.** Top: one point on a textured surface, projected through each eye onto a reference plane. Bottom: the two projected patterns. The lateral shift between them becomes a phase difference. At this depth the small-displacement approximation overestimates the shift by about 7 percent.
> Alt text: Top: a diagram with two eyes at the bottom, rays rising to a point on a horizontal surface, and their crossings on a dashed reference line joined by a double arrow. Bottom: two sinusoidal curves, one blue and one orange, offset horizontally from each other.
> Source: Image created by author using Matplotlib (script F03_depth-from-phase.py).

Eye rotation can also compensate for a relative displacement of the retinal images. We keep the eyes fixed in this analysis. In the wallpaper experiment, the same effect appears as a change in vergence.

The argument so far sets out two conditions for stereo depth from two images. First, the object must be confined along the axis so that both eyes sample components of the same surface. An extended object gives each eye its own components, with no relation between them. Second, the visual system must combine the two images with a nonlinear operation. Each eye samples a different spatial frequency component, and no linear combination of the two images can relate them. A product of the two images can. Neither condition is enough on its own. Confinement supplies the relation, and the nonlinear comparison reads it out.

## Two Eyes and a Brain

The optics is linear, but the process in the brain is not. Measuring a relative phase means comparing two images, and that comparison is nonlinear. Ohzawa, DeAngelis and Freeman showed that many binocular neurons in the visual cortex respond in a way consistent with a nonlinear, multiplication-like combination of the two eyes' inputs [3]. That is a simplified model, not a complete account of the physiology, but it is the simplest operation that answers our question.

Suppose the two eyes produce the following patterns, after subtracting their mean intensities:

$$
I_L(x)=\cos(K_x x+\varphi_L)
$$

$$
I_R(x)=\cos(K_x x+\varphi_R)
$$

Multiply them and use a standard trigonometric identity:

$$
I_L(x)\,I_R(x)=\frac{1}{2}\cos(\varphi_L-\varphi_R)+\frac{1}{2}\cos(2K_x x+\varphi_L+\varphi_R)
$$

Averaged over several periods, the second term vanishes:

$$
\langle I_L(x)\,I_R(x)\rangle=\frac{1}{2}\cos\Delta\varphi
$$

The cosine does not distinguish positive from negative phase differences. We can fix that by shifting one image by a variable displacement *d* before multiplying:

$$
C(d)=\langle I_L(x)\,I_R(x+d)\rangle=\frac{1}{2}\cos(\Delta\varphi-K_x d)
$$

The correlation peaks where the shifted patterns coincide, at *d* = Δφ/*K*ₓ. This is a simple disparity detector.

Now return to the paradox. Let modulation *A* be transmitted only by the left eye, and modulation *B* only by the right eye, with the same absolute lateral frequency. Each one alone gives no correlation, because one eye sees a uniform field: *C*[*A*] = 0 and *C*[*B*] = 0. For their superposition, however,

$$
C[A+B]\neq C[A]+C[B]
$$

The optics is linear. The correlation is not. The cross term survives only when the two modulations share the same absolute lateral frequency, which is exactly what a shared surface provides.

The nonlinear step lets us compare information from different three-dimensional frequencies. The surface assumption lets us read that comparison as depth. The surface provides the relationship, and the correlation extracts it.

This is a simplified model of stereoscopic processing. It is not a claim that the brain runs this particular algorithm.

## A Few Reasonable Assumptions

Before a correlation peak can be read as the depth of an object, three assumptions are needed. First, we are locally looking at a surface. That fixes the relation between the frequencies the two eyes transmit. Second, similar patterns in the two images come from the same physical structure. Without this, a correlation peak says nothing about where that structure is. Third, neighboring points usually have similar depths. Object edges are the obvious exception.

These are the constraints that David Marr and Tomaso Poggio formalized as uniqueness and continuity in their cooperative model of stereo [2]. They are assumptions of our simplified reconstruction, not requirements for all stereoscopic vision.

> **Whenever an algorithm makes assumptions, we can seek conditions where they fail.**

## The Wallpaper Illusion

Figure 4 is a perfectly periodic wallpaper motif, a disk and a diamond on a 20 mm tile, with two fixation dots above it. The motif is not random, so it is easy to see as a pattern. Use the same viewing method as for the mountain later on:

- Scale the image until the two fixation dots are 20 mm apart on your screen.
- View it from about 40 cm.
- Relax your eyes, as if looking at something behind the screen. Do not converge them. Converging puts the pattern in front of the screen instead.
- Let the two fixation dots merge into one central dot, with an extra dot on either side.
- Notice the apparent depth of the pattern.

![Figure 4](F04_wallpaper.png)
> Caption: **Figure 4.** A wallpaper motif, a disk and a diamond on a 20 mm tile, repeated horizontally and vertically, with two fixation dots 20 mm apart above it. Scale the image before viewing, as described in the text.
> Alt text: A regular grid of white circles and diamonds on a black field, in alternating rows, with two small black dots in a narrow band above the grid.
> Source: Image created by author using NumPy and Matplotlib (script F04_wallpaper.py).

Return to the correlation function. It does not have one maximum but infinitely many. The possible displacements are

$$
d_n=\Delta x+np
$$

where *p* is the repetition period. Each of them produces the same correlation, so the correlation alone cannot tell them apart. Relaxed viewing changes the registration of the two retinal images through vergence. That changes which correspondence the visual system selects. Instead of matching a stripe with itself, it matches it with its neighbor. Nothing in the image has moved, yet the pattern appears at a different depth.

To make this quantitative we use the exact relation between screen separation *s* and apparent depth *z* behind the screen, derived from similar triangles:

$$
z=\frac{sL}{D-s}
$$

For *s* = 20 mm, the wallpaper appears about 178 mm behind the screen under relaxed viewing. Converging the eyes fuses the same two points with the opposite sign of *s*, which places the wallpaper about 94 mm in front of the screen. That is why the instructions ask for relaxed viewing. For *s* = 40 mm, the second correspondence places it at 640 mm. The linear estimate *p*/(2 tan θ), which gives 123 mm, is wrong at a separation this large. From here on, the exact relation is the one to use.

Recall the pair of modulations that caused the original paradox. With the axial frequency set to *K*ₓ tan θ, the two modulations

$$
A=\cos(K_x x-K_z z)
$$

$$
B=\cos(K_x x+K_z z)
$$

sum to

$$
A+B=2\cos(K_x x)\cos(K_z z)
$$

The modulation amplitude peaks repeat at intervals

$$
\Delta z=\frac{\pi}{K_z}
$$

Using the small-disparity relation, that interval is the same one as the linear estimate above. The ambiguity was already present in the original pair of frequencies.

That is amusing, but it is not much of a demonstration. We have only made a flat surface look like another flat surface. What happens if different parts of the wallpaper appear at different depths?

## Putting a Mountain into the Wallpaper

The apparent depth of the wallpaper depends on its repetition distance. Change that distance locally, and the depth changes locally. Varying the repetition distance across the image creates a surface that is not there.

Stripes have a drawback. Their deformation can often be seen without any stereo at all. Random dots avoid this. Béla Julesz showed that random-dot stereograms produce depth perception even though no monocular object is recognizable [1]. Christopher Tyler and Maureen Clarke later developed single-image versions [4]. Commercial Magic Eye books of the 1990s brought them to a wide audience. To avoid confusion with that commercial phenomenon, I refer to the image below as an autostereogram.

The construction works backwards from the surface we want. For a virtual depth profile *z*(*x*, *y*), the required separation on the screen follows from the exact relation:

$$
s=\frac{Dz}{L+z}
$$

Write the depth as a flat background at 177.8 mm behind the screen, plus a relief *h*(*x*, *y*). Positive *h* is away from the observer, so a mountain has *h* < 0. A background at 20 mm separation corresponds to a virtual depth of 177.8 mm. A peak at *h* = −40 mm lies at 137.8 mm, where the separation is about 16.7 mm. A relief of 30 to 40 mm corresponds to roughly 21 to 29 arcmin of relative disparity between peak and background. We have not tested this range with observers, so treat it as a starting point.

The image is built with a symmetric construction. Thimbleby, Inglis and Witten showed how to link points that are separated by the required distance and give them the same dot value, filling in random dots elsewhere [5]. We generated the image at 10 pixels per millimeter, so the pixel grid matches the physical scale.

We can check the construction without an observer. From the dots alone, we searched for the lag that maximized the local normalized correlation, within 13 to 22 mm. That range excludes zero lag, which matches an image with itself, and the double repeat near 40 mm. The recovered separation peaks at 16.6 mm, against 16.6 mm used to generate the image. Over the valid region, the median error is 0.07 mm. The recovered map shows the mountain where it was put. This check confirms the construction. It does not confirm what a human observer sees, and that test remains open.

![Figure 5](F05_mountain-autostereogram.png)
> Caption: **Figure 5.** Random-dot autostereogram of a mountain. The two fixation dots above the pattern are 20 mm apart at the intended size. Use the same relaxed viewing as in the wallpaper experiment, and look through the picture rather than at it.
> Alt text: A dense black-and-white random-dot pattern filling a rectangle, with two small black dots in a band above it. At first glance it looks like noise.
> Source: Image created by author using NumPy and Matplotlib (script F05_mountain-autostereogram.py).

Scale the image until the fixation dots are 20 mm apart. Relax your eyes as you did for the wallpaper, and look through the picture. Let the two fixation dots merge, then keep your eyes relaxed while you explore the emerging landscape.

Not everybody can perceive stereoscopic depth, and seeing an autostereogram can take practice even with normal binocular vision. If nothing appears after a few minutes, that is common, and it says little about your eyes.

Once you have seen the mountain, or given up, Figure 5b shows the depth map used to generate it.

![Figure 5b](F05b_depth-map-reveal.png)
> Caption: **Figure 5b.** The depth map used to generate Figure 5. Contours mark relief levels of 5, 15, 25 and 35 mm toward the viewer. The mountain is the brightest region.
> Alt text: A color map of relief over a rectangle. A single high peak sits near the center, with a broad shoulder to its left and a weaker ridge at right. White contour lines mark the levels.
> Source: Image created by author using Matplotlib (script F05b_depth-map-reveal.py, produced by F05_mountain-autostereogram.py).

There is no mountain behind your screen. There is no mountain in front of it either. But there is a good reason you might see one.

## What Do We Actually See?

In the previous article, an optical imaging system acted as a spatial frequency filter. A second eye gives us a second filter. A brain changes the problem, because it compares the frequencies, combines them and interprets the relationships between them. In doing so it makes assumptions about the world that produced them.

Most of the time those assumptions are remarkably successful. Occasionally they let us hide a mountain in a collection of random dots.

The very assumptions that allow us to see in three dimensions also allow us to see three dimensions where there are none. Our eyes have not been fooled. Our interpretation has.

## References

1. B. Julesz, "Binocular depth perception of computer-generated patterns," *Bell System Technical Journal*, 39, 1125–1162 (1960). DOI: [to verify].
2. D. Marr and T. Poggio, "Cooperative computation of stereo disparity," *Science*, 194, 283–287 (1976). DOI: [to verify].
3. I. Ohzawa, G. C. DeAngelis and R. D. Freeman, "Stereoscopic depth discrimination in the visual cortex: Neurons ideally suited as disparity detectors," *Science*, 249, 1037–1041 (1990). DOI: [to verify].
4. C. W. Tyler and M. B. Clarke, "Autostereogram," *Proceedings of SPIE*, 1256 (1990). DOI: 10.1117/12.19904 [title and venue to verify against the original].
5. H. W. Thimbleby, S. Inglis and I. H. Witten, "Displaying 3D images: Algorithms for single-image random-dot stereograms," *Computer*, 27(10), 38–48 (1994). DOI: [to verify].
