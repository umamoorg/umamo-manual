**************************
Generating Meshes from Art
**************************

Most meshes are generated.  Umamo reads the pixels of a drawable's art and builds a mesh that follows its shape with evenly spaced vertices.  There are two commands: :guilabel:`Generate Mesh from Art` makes a mesh that follows the art and :guilabel:`Generate Quad Mesh` makes a rectangle.  Both can be run again on a drawable that already has a mesh, and the rig on that mesh is kept.

Generate Mesh from Art
======================

.. admonition:: Reference
	:class: refbox

	:Mode: Object Mode, Edit Mode
	:Menu: Context menu
	:Shortcut: :kbd:`Shift-M`

Replaces the mesh of each selected drawable with a new one made from its art.  It is also available from the :guilabel:`Generate Mesh from Art` button in the Data tab of the Properties editor and from the command palette.  See :doc:`/editors/properties/data_tab`.

The command also applies to every drawable that shares art with the selection.  A copy made with Duplicate draws from the same place on the atlas as the original, so both get the new mesh.

It is available when the puppet has art on an atlas and the mode is not Pose Mode.  The whole run is one undo step.  A notice is shown if nothing in the selection can be meshed.

.. figure:: /images/modelling/generate_mesh.webp

	A plain quad and the mesh that Generate Mesh from Art makes.

Presets
=======

A **preset** is a set of values to start from.  The :guilabel:`Preset` row of the operation strip fills in the spacings, margins, outline points, minimum angle, and strand width, and leaves the other rows as they are.  A new run starts from the :guilabel:`Mesh Generation Preset` in Settings, which is :guilabel:`Standard` by default.  See :doc:`/interface/settings`.

.. list-table::
	:header-rows: 1

	* - Setting
	  - Standard
	  - Fine
	  - Coarse
	* - :guilabel:`Outline Spacing`
	  - 32
	  - 20
	  - 48
	* - :guilabel:`Interior Spacing`
	  - 48
	  - 28
	  - 72
	* - :guilabel:`Outer Margin`
	  - 4
	  - 3
	  - 6
	* - :guilabel:`Inner Margin`
	  - 8
	  - 6
	  - 12
	* - :guilabel:`Minimum Margin`
	  - 2
	  - 1.5
	  - 3
	* - :guilabel:`Minimum Outline Points`
	  - 6
	  - 8
	  - 4
	* - :guilabel:`Minimum Angle`
	  - 20
	  - 24
	  - 15
	* - :guilabel:`Strand Width`
	  - 40
	  - 26
	  - 60

Standard
--------

The default.  It balances following the art closely against a mesh that is light to draw and easy to rig.

Fine
----

Closer vertices, thinner margins, and a higher minimum angle.  The mesh follows the art more closely and bends more smoothly, but it has more vertices to draw and to rig.

Coarse
------

Wider spacing and a lower minimum angle, which gives fewer vertices.  Use it for art that does not bend much.

Settings
========

A generated mesh has three kinds of vertices:

* **Outline** - Runs around the art, slightly outside its edge.
* **Inner ring** - Runs inside the edge of the art.
* **Interior** - An even grid that fills the rest.

Very thin art, such as a lock of hair, is meshed as a strip of **rungs** that pair up the two sides of the strand.  After the first pass, vertices are added to break up thin sliver triangles so that the mesh bends smoothly, up to the vertex budget.

Each row of the operation strip is one setting.  Distances are in pixels of the art.  A value outside the range in the table is brought to the nearest limit.  The command-line tool has the same settings.  See :doc:`/command_line/mesh`.

.. list-table::
	:header-rows: 1

	* - Setting
	  - Range
	  - Description
	* - :guilabel:`Preset`
	  - Standard, Fine, Coarse
	  - The values to start from.
	* - :guilabel:`Alpha Threshold`
	  - The threshold of the atlas to 255
	  - How opaque a pixel must be to count as art.  Fainter pixels, such as stray eraser marks, are not meshed.  It cannot be lower than the alpha threshold that the atlas was packed with, which is 1 unless it was changed in :guilabel:`Repack Atlas`.  See :doc:`/artwork/atlas_packing`.
	* - :guilabel:`Outline Spacing`
	  - 1 to 512
	  - The target distance between vertices along the outline.
	* - :guilabel:`Interior Spacing`
	  - 1 to 512
	  - The target distance between the vertices of the inner ring and of the grid.
	* - :guilabel:`Outer Margin`
	  - 0 to 64
	  - How far outside the art the outline runs, where the shape allows.
	* - :guilabel:`Inner Margin`
	  - 0 to 256
	  - How far inside the edge of the art the inner ring runs.  0 means no inner ring.
	* - :guilabel:`Minimum Margin`
	  - 0.5 to 64
	  - The closest that the outline may come to the art.
	* - :guilabel:`Minimum Outline Points`
	  - 3 to 256
	  - The fewest vertices that one outline ring may have, however small its piece of art is.
	* - :guilabel:`Minimum Angle`
	  - 0 to 33
	  - Adds vertices to break up thin triangles until the narrowest corner of each is at least this many degrees.  Higher values give more even triangles and more vertices.  A corner made by the outline itself, such as the tip of a lock of hair, cannot be widened.  0 adds none.
	* - :guilabel:`Vertex Budget`
	  - 16 to 4096
	  - The most vertices that one mesh should have.  See `Results and Skipped Meshes`_ for art that does not fit.
	* - :guilabel:`Interior Thinning Limit`
	  - 1 to 64
	  - When the art needs more vertices than the budget, the interior is thinned first, up to this many times the outline spacing.  Past that the outline is thinned as well.  A higher value keeps more detail in the outline and a lower value keeps the interior even.
	* - :guilabel:`Fill Holes`
	  - On or off
	  - See `Fill Holes and Strand Rungs`_.
	* - :guilabel:`Strand Rungs`
	  - On or off
	  - See `Fill Holes and Strand Rungs`_.
	* - :guilabel:`Strand Width`
	  - 1 to 256
	  - Art narrower than this is meshed as a strand when :guilabel:`Strand Rungs` is on.
	* - :guilabel:`Deformation Tolerance`
	  - 0.1 to 64
	  - See `Deformation Tolerance`_.

Deformation Tolerance
=====================

A drawable that is already rigged has keys on its mesh and may have blend shapes.  The new mesh takes over the motion of the old one so that the rig is kept:

* **Inside the old mesh** - A new vertex takes the motion of the three corners of the triangle that it falls in, blended by how near it is to each.  Its texture coordinate and its blend shape motion are blended in the same way.
* **Outside the old mesh** - A new vertex takes the motion of the nearest point on the old boundary and never more than that.
* **Glued vertices** - Copied exactly along with their glue.  Glue can come from an imported file.
* **Winding** - The triangles keep their winding, so a mirrored drawable is not flipped.

This blending is only approximate.  :guilabel:`Deformation Tolerance` is how far in pixels the new mesh may differ from the shape of the old one, at rest and at every key.  Where it would differ by more, the old vertices are kept in the new mesh.  A smaller tolerance keeps more of the old vertices and gives a less even mesh.  A larger tolerance gives a cleaner mesh whose motion may differ more.  The default is 0.5.

Fill Holes and Strand Rungs
===========================

:guilabel:`Fill Holes` is off by default, and openings in the art, such as the gaps in lace or a web, are cut out of the mesh.  With it on, the holes are meshed over and each piece of art becomes one sheet.  A hole smaller than the outline spacing is always meshed over.

:guilabel:`Strand Rungs` is on by default.  Art narrower than :guilabel:`Strand Width` is meshed as an even strip with a single run down its center instead of being outlined.  Raise :guilabel:`Strand Width` to mesh wider straps and locks as strips too, or lower it to give more of them an inner ring.  The presets set it to the width at which an inner ring no longer fits.

Generate Quad Mesh
==================

.. admonition:: Reference
	:class: refbox

	:Mode: Object Mode, Edit Mode
	:Menu: Context menu

Replaces the mesh of each selected drawable with a single rectangle of two triangles around its art.  This is the mesh with the fewest vertices that still covers the drawable, for art that does not need to bend within itself.  Like Generate Mesh from Art, it also applies to the drawables that share art with the selection, is one undo step, and keeps the rig.  It is also available from the :guilabel:`Generate Quad Mesh` button in the Data tab and has no default shortcut.

It has two settings:

:guilabel:`Margin`
	How far the rectangle extends past the visible art and past any glued vertex on every side, from 0 to 64 pixels.  The default is 2.

:guilabel:`Alpha Threshold`
	How opaque a pixel must be to count as visible art.  It has the same lower limit as in Generate Mesh from Art.

Initial Mesh on Import
======================

Every drawable gets a mesh when its artwork is imported, so these commands do not have to be run first.  :guilabel:`Initial Mesh` in the :guilabel:`Import` category of Settings sets which kind:

* :guilabel:`Generated from Art` - Each drawable gets a mesh that follows its art, using the :guilabel:`Mesh Generation Preset`.  This is the default.  A layer that cannot be meshed from its art gets a quad instead.
* :guilabel:`Quad` - Each drawable gets a rectangle with the :guilabel:`Birth Mesh Margin`, which is 2 by default.

See :doc:`/artwork/importing`.

Results and Skipped Meshes
==========================

When a run finishes, a notice reports how many meshes were generated.  Some drawables can be skipped or meshed differently than asked, and the log has a line for each of them.  See :doc:`/editors/logs`.

* **Skipped** - The drawable could not be meshed, for example because nothing in its layer reaches the alpha threshold.
* **Built coarser** - The art needed more vertices than the :guilabel:`Vertex Budget`, so the interior and then the outline were thinned.
* **Redone with a higher budget or with holes filled** - The art did not fit the budget even when thinned, so a higher budget was tried, up to 4096, and then filling the holes.
* **Pinned art has no room to grow** - The new mesh extends past the art, and the art is pinned on its page with no room around it.  Unpin it in the UV Editor or lower the margin.  See :doc:`/editors/uv_editor/placement`.
* **Too many vertices** - The art needs more than 4096 vertices even with its holes filled.  Raise the :guilabel:`Alpha Threshold` or lower the :guilabel:`Minimum Outline Points`.
* **Glued** - Most of the vertices of the mesh are glued to other meshes, so the mesh is left as it is.
* **No room on the atlas** - The atlas pages have no room for the larger meshes, so nothing is generated.  A mesh reserves the area that it covers, so smaller margins need less room.  See :doc:`/artwork/atlas_packing`.
* **The puppet changed** - The puppet was edited during the run, so nothing is applied.  Run it again.

A skipped drawable keeps its old mesh.  See :doc:`/troubleshooting/common_messages` for the notices.

Adjusting After the Run
=======================

After a run, its settings can be changed in the operation strip.  To view them click on the strip's title or press :kbd:`F9`.  Changing a setting redoes the run from the same starting point as part of the same undo step, so you can try different presets and settings and see the result.  For Generate Quad Mesh the strip has :guilabel:`Margin` and :guilabel:`Alpha Threshold`.  See :doc:`/interface/operation_strip`.

The first run starts from the preset in Settings.  Later runs start from the values of the last run until Umamo is closed.  The strip is also shown after a run that generated nothing, if a setting could help the drawables that were skipped.

.. seealso::

	* :doc:`/modelling/meshes`
	* :doc:`/artwork/importing`
	* :doc:`/interface/operation_strip`
	* :doc:`/command_line/mesh`
	* :doc:`/interface/settings`
