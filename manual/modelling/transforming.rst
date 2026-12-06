************
Transforming
************

Transforming moves, rotates, or scales the selection with the pointer in the 2D Viewport.  The three transforms are Grab, Rotate, and Scale.  Vertex Slide and Duplicate move the selection in the same way.  If you need precision in your transformations then type in exact values instead, see `Exact Values`_.

Grab, Rotate, and Scale
=======================

The transforms are **modal**.  After the shortcut or the toolbar button is pressed, the selection follows the pointer until the transform is confirmed or cancelled.

* :kbd:`Enter` or a click - Confirms.
* :kbd:`Escape` or a right-click - Cancels and puts the selection back.
* The pointer wraps around at the edge of the area, so a long drag does not run out of room.
* While proportional editing is on, the wheel changes its size.  See :doc:`/modelling/proportional_editing`.
* A badge at the top of the viewport shows the transform, the locked axis, and the proportional editing in use.

A confirmed transform is one undo step, and its values can then be changed in the operation strip.  See `Operation Strip`_.

What is transformed depends on the mode and on the area under the pointer:

.. list-table::
	:header-rows: 1

	* - Where
	  - Transforms
	* - The 2D Viewport, Object Mode
	  - The selected drawables and warp deformers as whole objects
	* - The 2D Viewport, Edit Mode
	  - The selected vertices, edges, or faces, or the selected lattice points
	* - The 2D Viewport, Pose Mode
	  - The selected lattice points of a warp deformer at the current pose
	* - The UV Editor
	  - The texture coordinates in Edit Mode or the placed art in Object Mode.  See :doc:`/areas/uv_editor/editing` and :doc:`/areas/uv_editor/placement`.

The commands are named for vertices, such as :guilabel:`Grab Vertices`, and have the same names in all of these places.

.. video:: /images/modelling/proportional.mp4
	:caption: A grab in progress.
	:autoplay:
	:loop:
	:muted:

Grab
----

.. admonition:: Reference
	:class: refbox

	:Menu: Toolbar
	:Shortcut: :kbd:`G`

Moves the selection with the pointer.

Rotate
------

.. admonition:: Reference
	:class: refbox

	:Menu: Toolbar
	:Shortcut: :kbd:`R`

Rotates the selection around the `Pivot Point`_.

Scale
-----

.. admonition:: Reference
	:class: refbox

	:Menu: Toolbar
	:Shortcut: :kbd:`S`

Scales the selection around the `Pivot Point`_ as the pointer moves toward or away from it.

Axis Constraints
================

During a Grab or a Scale, :kbd:`X` locks the transform to the horizontal axis and :kbd:`Z` locks it to the vertical axis.  Press the same key again to unlock.  The badge shows ``Along X`` or ``Along Z``.

The vertical axis is Z in the viewport.  In the UV Editor it is Y and runs down the page.

Rotate has no axis lock, except in Pose Mode, where :kbd:`X` and :kbd:`Z` turn the lattice points about that axis in depth.  The badge then shows ``About X`` or ``About Z``.  See :doc:`/rigging/depth_rotation`.

Pivot Point
===========

The pivot is the point that Rotate and Scale work around.  Grab does not use it.

.. list-table::
	:header-rows: 1

	* - Pivot
	  - Location
	* - :guilabel:`Median Point`
	  - The median of the selection.
	* - :guilabel:`Individual Origins`
	  - The center of each selected item separately.
	* - :guilabel:`Active Element`
	  - The active element, which is the last one selected.
	* - :guilabel:`2D Cursor`
	  - The 2D cursor.  See :doc:`/modelling/snapping`.

Set the pivot with the Transform Pivot Point control in the header of the 2D Viewport, the Pivot Point pie on :kbd:`Period`, or the commands of the same names in the command palette.  The pivot is shared by the viewport and the UV Editor.  See :doc:`/interface/pie_menus`.

Vertex Slide
============

.. admonition:: Reference
	:class: refbox

	:Mode: Edit Mode, Pose Mode
	:Command palette: :guilabel:`Vertex Slide`
	:Shortcut: :kbd:`Shift-V`

Slides the active vertex along one of the edges connected to it.  Click a vertex to make it active, then press :kbd:`Shift-V` with the pointer over the viewport.  The vertex follows the edge that best matches the direction of the pointer and switches to another edge as the pointer moves.  Confirm and cancel as with the other transforms.

Afterwards the operation strip has a :guilabel:`Factor` row, where 0 is the starting position and 1 is the vertex at the other end of the edge.  See :doc:`/interface/operation_strip`.

Vertex Slide depends on the position of the pointer, so it is not in the context menu, and it does not use proportional editing.  The slide does not start if the active element is not a vertex or if the vertex has no connected edges.

Duplicate
=========

.. admonition:: Reference
	:class: refbox

	:Mode: Object Mode, Edit Mode
	:Menu: Context menu
	:Shortcut: :kbd:`Shift-D`

Copies the selection and starts a Grab on the copy.  Cancelling the Grab leaves the copy on top of the original.  The copy and the Grab are separate undo steps.  The Grab only starts if the pointer is over a viewport.

In Object Mode it copies objects and in Edit Mode it copies mesh elements.  It is not available in Pose Mode.  See :doc:`/modelling/meshes` and :doc:`/modelling/parts_and_drawables` for what is copied.

Exact Values
============

Operation Strip
---------------

After a transform is confirmed, the operation strip shows its values: :guilabel:`Move X` and :guilabel:`Move Z` for a Grab, :guilabel:`Angle` for a Rotate, and :guilabel:`Scale X` and :guilabel:`Scale Z` for a Scale.  A Grab of lattice points also has :guilabel:`Move Depth`, and a Rotate in Pose Mode also has :guilabel:`Axis`, :guilabel:`Depth`, and :guilabel:`Surface`.  Changing a value redoes the transform from where it started.  To view the values click on the strip's title or press :kbd:`F9`.  The strip also has the proportional editing settings.  See :doc:`/interface/operation_strip`.

Values typed into the Properties area or the sidebar also show in the strip as a Grab or a Scale.

Properties Transform Rows
-------------------------

In Object Mode, the Object tab of the Properties area has :guilabel:`Position X`, :guilabel:`Position Z`, :guilabel:`Size X`, and :guilabel:`Size Z` for a drawable or a warp deformer.  The position is the center of the box around the object and the size is the width and height of that box, in pixels as shown in the viewport.  They can only be edited in Object Mode while every parameter is at its default.  See :doc:`/areas/properties/object_tab`.

Sidebar Fields
--------------

The :guilabel:`Item` tab of the sidebar has the same fields in Object Mode.  In Edit Mode and Pose Mode it has the X and Z position of the selected vertex or lattice point, or the median of several, and the :guilabel:`Depth` of lattice points.  Typing a value moves the selection there.  See :doc:`/areas/viewport_2d/sidebar`.

Transforming Warps
==================

A warp deformer can be transformed in all three modes with a different result in each:

* **Object Mode** - Moves, rotates, or scales the whole warp.  The lattice is transformed at every key, so the motion of the warp is kept.  Everything inside the warp follows.  An object that is selected and is also inside a selected warp is only moved once.
* **Edit Mode** - Reshapes the lattice at rest.  The contents of the warp are kept in place and the keyed shapes of the lattice are resampled to follow the new shape.  A notice is shown if the new shape folds over or collapses at something inside it, which then does move, or if the keyed shapes could only be resampled approximately.  Check the motion afterwards.  See :doc:`/rigging/deformers`.
* **Pose Mode** - Reshapes the lattice at the current pose.  The shape is not keyed until a key is inserted with :kbd:`I`.  Moving the parameters before then discards the unkeyed edits.  Undo brings them back.  A rotate can also turn the lattice in depth.  See :doc:`/rigging/posing_warps` and :doc:`/rigging/depth_rotation`.

Current Limitations
===================

* Only drawables with a mesh and warp deformers can be transformed as objects.  Parts, rotation deformers, and drawables without a mesh are skipped.  A notice is shown if nothing in the selection can be transformed.
* In Object Mode a transform is only allowed while every parameter is at its default.  Otherwise a notice is shown.  Reset the parameters in the Parameters area first.
* A transform does not snap while it runs and has no modifier for fine control.  To place the selection exactly, use a snap command afterwards or type the value.  See :doc:`/modelling/snapping`.

.. seealso::

	* :doc:`/interface/pie_menus`
	* :doc:`/interface/operation_strip`
	* :doc:`/modelling/proportional_editing`
	* :doc:`/modelling/snapping`
	* :doc:`/rigging/deformers`
	* :doc:`/troubleshooting/common_messages`
