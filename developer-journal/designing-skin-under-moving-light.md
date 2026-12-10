# Designing Skin Under Moving Light

The first fix gave our black mannequin a sculpted head. The silhouette got better, but we still had a question: could the surface hold up when the camera moved close?

![Side-by-side 3D material test: smooth obsidian on the left and the same sphere with cellular normal detail on the right.](./assets/obsidian-material-preview.jpg)

So we took the character out of the test. Two spheres, one lighting setup. On the left, smooth obsidian. On the right, the same geometry with a 256 × 256 normal map. The texture weighed 52,500 bytes as a PNG. It changed how the highlights broke across the surface without adding polygons. We enlarged the cells for the comparison; that scale would look stamped onto a face.

That test sent us back to the references. [Donner and Jensen’s skin-shading study](https://cseweb.ucsd.edu/~henrik/papers/skin_bssrdf/) models both the light that reflects off skin and the light that scatters beneath it. A [follow-up study](https://cseweb.ucsd.edu/~ravir/skin.pdf#page=1) shows why veins belong in that second conversation. A vein should read as soft color beneath the surface, while pores and fine creases should change the highlight at the surface. Those are two different controls.

Next comes the shot we actually care about: the original mannequin turns under a moving light. Keep the rig, silhouette, and wardrobe. Compare the surface layers one at a time, then back the camera up to street distance. From there, the character should still read as black obsidian.

**What’s verified:** The head prototype rendered on the original rig in a private browser test. The standalone material comparison rendered with identical geometry and lighting. We haven’t combined the two, tested the moving-light result on a physical iPad, or changed the live game.
