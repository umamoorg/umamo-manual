*********
Deformers
*********

Deformers move the art.  Each drawable follows a chain of deformers and the parameters that they are keyed on move the deformers.  Umamo can create and shape warp deformers.  Rotation deformers are kept from an import, but cannot be created yet.  See :doc:`/modelling/index` for the art that they move.

Warp and Rotation Deformers
===========================

There are two kinds of deformer, the same as in Cubism:

* **Warp deformer** - A lattice, which is a grid of **control points** over the art.  Moving a control point smoothly bends the art inside the lattice.  A lattice has **rows** and **columns** of cells, and so (rows + 1) × (columns + 1) points.  A warp is used for a cheek that puffs, a strand of hair that sways, or a head that turns.
* **Rotation deformer** - A pivot.  It rotates, scales, and can mirror everything inside it around a point.  A rotation is used for a forearm that swings at the elbow.

Deformers can be nested without regard to the deformer type, so a rotation deformer can be parented to a warp and the reverse as well.  Deformers and drawables both have a parent deformer, and each follows its parent, which follows its own parent.  For example, a hand can be in a warp that is in a rotation that is in the warp of the body.  This is the deformer chain, and it is separate from the parts that stack the art.  See :doc:`/modelling/parts_and_drawables`.

The motion of a deformer comes from its **keys**.  A warp without keys has one shape and does not change with the parameters.  The rest shape of a keyed warp is its keyform at the default pose and the shapes at its other keys bend it.  See :doc:`/rigging/keyforms`.

Both kinds also have an opacity, a multiply color and a screen color that apply to everything inside them.  A rotation can also mirror its contents with :guilabel:`Flip X` and :guilabel:`Flip Y`.  See :doc:`/editors/properties/data_tab`.

What can be done with each kind:

.. list-table::
	:header-rows: 1

	* - Task
	  - Warp
	  - Rotation
	* - Create
	  - Yes, with :guilabel:`Create Warp Deformer`
	  - No
	* - Select, rename, delete, and reparent
	  - Yes
	  - Yes
	* - Shape in Edit Mode and pose in Pose Mode
	  - Yes
	  - No
	* - Move, rotate, and scale as an object
	  - Yes
	  - No
	* - Key the opacity and colors
	  - Yes
	  - Yes
	* - Edit the base angle
	  - —
	  - Yes, in the Properties editor
	* - Key the shape, which is the lattice or the pivot
	  - Yes, in Pose Mode
	  - No
	* - Key the flips
	  - —
	  - Yes, in the Properties editor

A model that was imported from a CMO3 or a MOC3 keeps its rotation deformers and plays them, and they are written back on export.

Creating a Warp
===============

A warp is created around existing art.  Select what it should contain and use :guilabel:`Create Warp Deformer`.

Create Warp Deformer
--------------------

.. admonition:: Reference
	:class: refbox

	:Mode: Object Mode
	:Menu: Context menu, Outliner row menu

Wraps the selection in a new warp.  It is also in the command palette and has no shortcut.  It is greyed out when nothing in the selection can be wrapped.

* Selected drawables that have a mesh and selected deformers are wrapped.  A selected part includes every drawable with a mesh inside it and inside its nested parts.
* If a selected deformer already contains a selected drawable, only the deformer is wrapped.
* The new warp is placed under the nearest deformer that contains everything selected or at the top level if there is none.  The wrapped items move under the new warp while keeping their rest position and keyed motion.
* The new warp is added to the part of the active item and is named ``Warp``, ``Warp.001``, and so on.

Nothing moves in the viewport.  The new warp starts as a lattice around the art with a margin and has no keys.

Afterwards its settings can be changed in the operation strip.  Changing one creates the warp again.  See :doc:`/interface/operation_strip`.

:guilabel:`Rows` and :guilabel:`Columns`
	The number of cells in the lattice.  A lock keeps their proportion.  The default is 5 by 5.  Under a keyed warp the default follows the cell size of that warp instead, from 5 up to 100, so that the new warp passes the motion of its parent on to the art.

:guilabel:`Margin`
	How far the lattice extends past the selection, as a percentage of the larger side of the selection.  The default is 10.

:guilabel:`Bilinear (Quad)`
	Only shown when the runtime target supports the bilinear method of Cubism 3.3.  See `Changing Resolution`_ and :doc:`/files/runtime_targets`.

.. figure:: /images/rigging/create_warp.webp

	A warp created around a part.

Selecting and Showing Lattices
==============================

The lattice of a selected warp is drawn over the art in Object Mode and Pose Mode as a grid with a dot at every control point.  The active warp and the other selected warps have different colors.  A lattice follows its art as the parameters move.

* :guilabel:`Deformers` overlay - Draws the lattice of every warp.  The lattices that are not selected are drawn with only their outer edges and four corner points, so that the art inside them can still be clicked.
* **Click on a control point or a grid line** - Selects the warp.  A click anywhere else selects the art.
* :kbd:`Alt`-click - Lists the lattices and the art under the pointer, with the lattices first.
* **Box Select** and **Circle Select** - Select a warp when the center of its lattice is inside.
* **Outliner** and :guilabel:`Select All` - Also select warps.

A lattice is only shown when the warp, its parents, and the parts that it is in are shown.  A warp that is not selectable cannot be clicked.  In Edit Mode only the lattices that are being edited are drawn.  The lattice colors are set under :guilabel:`Lattice` in the :guilabel:`Colors` category of Settings.  See :doc:`/editors/viewport_2d/overlays` and :doc:`/interface/settings`.

Editing a Lattice
=================

Edit Mode shapes the lattice at rest.  Select the warp and press :kbd:`Tab`.  The control points are then selected and moved like the vertices of a mesh.  The select modes :kbd:`1`, :kbd:`2`, and :kbd:`3` select points, grid lines, or cells, and the status bar counts the selection.  Box select, circle select, :guilabel:`Select Linked`, Grab, Rotate, Scale, :guilabel:`Vertex Slide` along a grid line, pivots, proportional editing, and snapping all work as they do on a mesh.  See :doc:`/modelling/modes`, :doc:`/modelling/selecting`, and :doc:`/modelling/transforming`.

The lattice is always drawn as a grid of quads, even for a warp that uses the older method of two triangles for each cell.

Edit Mode differs from posing in two ways:

* **The art stays in place** - The contents of the warp are fitted to the reshaped lattice so that they keep their rest position.  If the new shape folds over or collapses at something inside it, that item cannot be kept in place, and a notice shows how many moved.
* **The keyed motion is kept** - The keyforms of the warp are reshaped with it, and the motion of its contents is mapped to the new shape.  On a curved lattice the result is close but not exact.

Merge, Connect, Rip, and Duplicate do not work on a lattice because its grid is fixed.  See :doc:`/modelling/meshes`.

A warp that has no lattice or is not drawn at the default pose cannot be edited.  See :doc:`/modelling/modes`.

To shape a lattice at another pose so that the shape becomes a key, use Pose Mode.  See :doc:`/rigging/posing_warps`.

Moving a Whole Warp
===================

In Object Mode, Grab, Rotate, and Scale work on the whole warp.  Every key of its lattice moves with it, so the motion of the warp is kept, and the art follows.  The position and size fields of the Properties editor and the sidebar do the same with exact values.  This only works at the default pose.  An item that is selected together with a warp above it is only moved once.  Duplicate also copies a warp along with its keyforms.  See :doc:`/modelling/transforming` and :doc:`/modelling/meshes`.

Changing Resolution
===================

The resolution of a lattice is its number of rows and columns.  More cells give finer control over the bend but more points to key.  Changing the resolution does not move the art.  The keyforms are resampled by evaluating the old lattice at the new control points, so the lattice keeps its shape with a different number of cells.

* **Exact** - When the new lattice is a whole-number refinement of the old one in bilinear mode, such as 4 rows to 8.
* **Approximate** - For any other size.  A notice says so and shows how many items inside the warp could not be kept in place.  Check the motion afterwards.

:guilabel:`Bilinear (Quad)` in the Data tab turns the default bilinear method of Cubism 3.3 on and off.  Changing it also keeps the art in place at rest and the warp will deform with the older method.  It is only shown when the runtime target supports it and is not recommended for new puppets.  See :doc:`/files/runtime_targets`.

:guilabel:`Rows`, :guilabel:`Columns`, and :guilabel:`Bilinear (Quad)` can only be changed in Edit Mode and are dimmed in Object Mode and Pose Mode.  When changing the lattice resolution the selected points of lattice will be cleared.

Rows and Columns
----------------

The Data tab of a warp has :guilabel:`Rows` and :guilabel:`Columns`, each from 1 to 100, with a lock that keeps their proportion.  After a change the operation strip has the same two fields for trying other sizes.  See :doc:`/editors/properties/data_tab`.

Subdivide Lattice
-----------------

.. admonition:: Reference
	:class: refbox

	:Mode: Edit Mode
	:Menu: Context menu

Doubles the rows and columns of the lattices that are being edited.  When several warps are being edited, all of them are subdivided.  Afterwards the operation strip has :guilabel:`Row Splits` and :guilabel:`Column Splits`, which set how many cells each cell is divided into, up to 10.  It is also in the command palette and has no shortcut.

Parents and Keep in Place
=========================

The parent of a deformer or a drawable is set with the :guilabel:`Parent Deformer` field of the Object tab.  A deformer can also be dragged onto another deformer in the Outliner.  See :doc:`/editors/properties/object_tab` and :doc:`/editors/outliner`.

A new parent changes the chain that moves the item, which would make it jump.  :guilabel:`Keep in Place` in the operation strip prevents this and is on by default.

* **On** - The item keeps its rest position and its keyed motion under the new parent.
* **Off** - The item keeps its values and follows the new parent.

:guilabel:`Keep in Place` keeps the rest position and the shape of the motion.  It does not keep the motion of the old parent, so the item follows the motion of the new one.

If the new chain cannot map the position of an item, the item is moved without keeping its place and a notice is shown.  See :doc:`/troubleshooting/common_messages`.

Dragging a deformer among its siblings only changes their order and does not show an operation strip.

Deleting a Deformer
===================

:guilabel:`Delete` in the Outliner removes a deformer without confirmation.  The deformers and drawables inside it move to its parent and keep their rest position.  The motion of the deleted deformer is lost, so the art that was inside it no longer follows the parameters that the deformer was keyed on.  A notice is shown if anything could not be kept in place.  See :doc:`/editors/outliner`.

Current Limitations
===================

* Rotation deformers cannot be created, shaped in Edit Mode, or posed, and they cannot be moved, rotated, or scaled as objects.  Their base angle, opacity, colors, and flips can be edited in the Properties editor.
* A warp cannot be created empty.  :guilabel:`Create Warp Deformer` needs something to wrap.
* Deformers cannot be hidden in Umamo.  A deformer that is hidden in an imported file hides everything inside it.
* Reparenting a deformer keeps the rest position of its contents but not the motion of its old parent.
* The pivot of a rotation deformer and the vertices of a drawable cannot be keyed by hand.  Their keys come from an imported model.

.. seealso::

	* :doc:`/modelling/modes`
	* :doc:`/modelling/transforming`
	* :doc:`/rigging/posing_warps`
	* :doc:`/editors/properties/data_tab`
	* :doc:`/editors/outliner`
