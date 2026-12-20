# QuadLab

[Play in your browser](https://markoblogo.github.io/framewright/quadlab/) · [Studio landing](https://markoblogo.github.io/framewright/#quadlab) · [Game source on gh-pages](https://github.com/markoblogo/framewright/tree/gh-pages/quadlab) · [Watch the full walkthrough](https://youtu.be/LZKcmRCQ7EI)

QuadLab is a five-level topology puzzle built for Framewright. It explores how a choice of edges affects a surface after subdivision. QuadCut inspired the exercise. Framewright wrote the game code and created its island artwork independently.

## First cut

Choose an island and press Play. Select two dots on the same face to connect them. A quad has four sides. Try skipping two dots along the boundary of the current face. The game rejects crossing edges, odd-sided splits and cuts that leave no solution under the current rules.

| Island | Goal | Extra rule | Distinct solutions |
| --- | --- | --- | ---: |
| The wing plate | 4 quads | Connect ten dots with three cuts | 55 |
| Single use | 5 quads | Each dot takes at most one cut | 6 |
| Keep clear | 5 quads | Avoid red locks and use a dot at most twice | 4 |
| Twin hubs | 6 quads | Give both gold hubs two cuts each. Avoid red. Other dots take at most one cut. | 3 |
| Final assembly | 7 quads | Apply the same rules to a 16-vertex plate with four locks | 1 |

A solution is a set of cuts. Changing their order leaves the solution unchanged. All five levels are available from the start. Each clear earns 100 points, with 100 more for avoiding hints and another 100 for avoiding mistakes and undo. Only the best result per island counts. The maximum is 15 stars and 1,500 points.

Use Hint for a valid next cut, Undo or Ctrl/Cmd + Z to step back, and Reset for a fresh attempt. Escape cancels a selection or returns to the map. Browser storage retains best scores when available. Reloading clears unfinished cuts. Clearing site data also clears scores.

## From puzzle to mesh

Drag the preview or focus it and use the arrow keys to rotate. After solving, select Base or Smooth and press Export OBJ. The preview angle does not change the mesh coordinates. Base is a closed plate with matching top and bottom cuts. Smooth applies two Catmull–Clark subdivision passes. Import the file as Wavefront OBJ with Y up. Units are arbitrary.

Try both exports on Final assembly. The seven quads on each side and sixteen rim faces give 30 base faces. Each pass splits every quad into four, giving 480 smooth faces. Compare the rim and the edge flow in wireframe view. The game checks legal cuts. It does not grade the shape or deformation quality of the resulting quads.

## Verification and maintenance

The [Pages deployment](https://github.com/markoblogo/framewright/actions/runs/50648982649) serves the static game. The landing links to it through a relative path. Keep the game files in the Pages branch when refreshing the site. See [site maintenance](site.md#quadlab).

A traversal covered 416 distinct cut states without a dead end. Ten sample exports, one per level and mode, imported into Blender 5.3 with closed, consistently wound meshes and positive volume. Browser checks at 390 and 1440 CSS pixels on the live site reached 15 stars, retained scores after reload and produced identical smooth exports for the last island. These are browser viewport tests. Physical phone behavior remains unverified.
