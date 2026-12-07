***************************
Depth Rotation and To Shape
***************************

Depth Rotation and To Shape shape a warp lattice in three dimensions.  A Depth Rotation turns the selected lattice points about the X or the Z axis and To Shape wraps them round a cylinder or a sphere.  You can use this rotation and shape features to build from primitive shapes then rotate them to create 3D effects, such as head rotations.  Both work on the lattice points of a warp deformer in Pose Mode.  See :doc:`/rigging/posing_warps`.

Lattice Depth
=============

The axes of Umamo are X across, Z up, and Y for depth into the screen.  Umamo uses the same axis conventions as Blender.  Every point of a warp lattice has a **depth**: How far behind the art it is, in pixels.  A negative depth is in front of the art plane.  The default is 0 which will perform a regular rotation around the selected axis.

The viewport shows the model from the front at all times in a flat orthographic projection.  To help understand which side of the warp lattice that you are viewing the back side of it is shaded differently.  See `Seeing the Back of a Lattice`_.

Depth is part of the shape of a lattice and is keyed with it.  It can also be set directly, in two places:

* **Sidebar** - The :guilabel:`Depth` field in the :guilabel:`Item` tab has the depth of the selected lattice points or the mean of several.  See :doc:`/areas/viewport_2d/sidebar`.
* **Operation Strip** - After a grab of lattice points, the :guilabel:`Move Depth` row moves them away from you, or closer with a negative value.  See :doc:`/interface/operation_strip`.

Only lattice points have depth.  The vertices of a mesh are always on the art plane and do not actually move along the Y axis.

Rotating in Depth
=================

.. admonition:: Reference
	:class: refbox

	:Mode: Pose Mode
	:Menu: Toolbar
	:Shortcut: :kbd:`R`, then :kbd:`X` or :kbd:`Z`

A depth rotation in Pose Mode is accessed the same way as a regular rotation and enabled by turning on an axis lock:

#. Select lattice points in Pose Mode and press :kbd:`R`.
#. Press :kbd:`X` to rotate about the X axis, which tips the points toward you and away, or :kbd:`Z` to rotate about the Z axis, which turns them left and right.
#. Move the pointer to set the angle.
#. Click or press :kbd:`Enter` to confirm, or right-click or press :kbd:`Escape` to cancel.

Press the key of the locked axis again to go back to the ordinary rotate or the other key to change the axis.  While an axis is locked, the badge at the top of the viewport reads ``About X`` or ``About Z``.

Performing a depth rotation moves each lattice point to visually match a 3D rotation and stores the depth information for the next rotation operation.

.. video:: /images/shared/depth_rotation.mp4
	:caption: Rotating a lattice that has been folded into a box shape.
	:autoplay:
	:loop:
	:muted:

Pivot Depth
-----------

The pivot of a depth rotation can be behind the art plane or in front of it.  With an axis locked, hold :kbd:`Ctrl` and roll the mouse wheel.  Up moves the pivot away from you and down brings it closer, 5 pixels for each notch.

A pivot at 0 is on the art plane and the points rotate around it like door turns on its hinge.  A pivot behind the art plane makes the points swing round it like a face does when the head turns.

While an axis is locked, an inset at the bottom right of the viewport draws the pivot and the art from the side.  Under it is a line such as ``Depth 40 px · Cylinder``, with the depth of the pivot and the surface.

The pivot depth setting is remembered for the next rotate operation.

Surface
-------

The **surface** option defines a shape for the art during the rotation.  For example, being able to give a face a curve to it with the cylinder option.  Press :kbd:`T` during the rotate to step through the four.  With no axis locked, a notice near the pointer names the new one, such as ``Surface: Cylinder``.

.. list-table::
	:header-rows: 1

	* - Surface
	  - Where each point starts
	* - :guilabel:`Unchanged`
	  - At the depth that it already has.  Use it to turn a lattice that was shaped before, by To Shape or by an earlier rotate.
	* - :guilabel:`Flat`
	  - On the art, at a depth of 0.
	* - :guilabel:`Cylinder`
	  - On a cylinder that runs along the axis of the rotate, with the pivot depth as its radius.
	* - :guilabel:`Sphere`
	  - On a sphere around the pivot, with the pivot depth as its radius.

The surface option is remembered for the next rotate, as the pivot depth is.  Outside a rotate in Pose Mode, :kbd:`T` toggles the toolbar.

Operation Strip Rows
--------------------

After a rotate in Pose Mode, the operation strip has three rows under :guilabel:`Angle`.  A rotate that was confirmed without an axis can be made into a rotate in depth here.

.. list-table::
	:header-rows: 1

	* - Row
	  - What it sets
	* - :guilabel:`Axis`
	  - :guilabel:`Y` for the ordinary rotate, or :guilabel:`X` or :guilabel:`Z` for a rotate in depth.
	* - :guilabel:`Depth`
	  - The depth of the pivot, in pixels.
	* - :guilabel:`Surface`
	  - :guilabel:`Unchanged`, :guilabel:`Flat`, :guilabel:`Cylinder`, or :guilabel:`Sphere`.

While the rotate runs, the status bar adds ``X / Z: Rotate in Depth`` and ``T: Surface`` to its hints, and ``Ctrl+Wheel: Depth`` once an axis is locked.  See :doc:`/interface/status_bar`.

To Shape
========

To Shape bends the selected lattice points round a cylinder or a sphere.  The middle of the selection keeps its size and the sides are drawn closer together toward the rim like a label looks when it is wrapped round a jar.  Each point also gets the depth that it has on the shape.

To Shape (Cylinder)
-------------------

.. admonition:: Reference
	:class: refbox

	:Mode: Pose Mode
	:Command palette: :guilabel:`To Shape (Cylinder)`

Wraps the selected lattice points round a cylinder.

To Shape (Sphere)
-----------------

.. admonition:: Reference
	:class: refbox

	:Mode: Pose Mode
	:Command palette: :guilabel:`To Shape (Sphere)`

Wraps the selected lattice points over a sphere.

.. warning::

	The sphere shape requires a high resolution lattice to get a convincing looking sphere.

Run either command from the command palette with the pointer over a 2D Viewport.  They have no menu entry and no default shortcut, but you can assign them one in the :guilabel:`Transform` category of :guilabel:`Keybindings`.  See :doc:`/interface/keymap`.

Both show the same rows in the operation strip, so a cylinder can be changed into a sphere afterwards:

.. list-table::
	:header-rows: 1

	* - Row
	  - Default
	  - What it sets
	* - :guilabel:`Shape`
	  - The command's
	  - :guilabel:`Cylinder` or :guilabel:`Sphere`.
	* - :guilabel:`Axis`
	  - Z
	  - The axis that the cylinder runs along.  :guilabel:`Z` bends the selection to the left and right and :guilabel:`X` bends it to the top and bottom.  The sphere does not use it.
	* - :guilabel:`Degrees`
	  - 360
	  - How far round the shape the selection wraps, from 0 to 360.  180 covers the front half, 360 goes all the way round so that the ends meet at the back, and 0 leaves the selection flat.
	* - :guilabel:`Factor`
	  - 1
	  - How far the points move toward the shape, from where they were at 0 to fully on it at 1.

The size of the shape is fitted to the selection, so that the selection wraps that many degrees round it.

The pivot is the one a rotate would use.  With :guilabel:`Individual Origins`, each lattice is shaped round its own center.  With any other pivot, the whole selection is shaped as one piece.  See :doc:`/modelling/transforming`.

A selection that does not spread out from the pivot, such as a single point, has nothing to bend and can not be reshaped.  A notice will appear to say, ``Nothing to shape: Select lattice points that spread out from the pivot.``

Turning the Shape
-----------------

To Shape sets up the next rotate in depth.  It puts the pivot depth at the center of the shape and sets the surface to :guilabel:`Unchanged`.  Press :kbd:`R` and then :kbd:`X` or :kbd:`Z`, and the lattice turns as the cylinder or the sphere would.

Undoing a To Shape does not put the pivot depth and the surface back.

Seeing the Back of a Lattice
============================

A lattice that is turned or wrapped far enough has cells that face away from you.  The :guilabel:`Dim Back-Facing` overlay draws them dimmer and :guilabel:`Back-Facing Opacity` sets how dim.  At 0 they are hidden and cannot be selected.  See :doc:`/areas/viewport_2d/overlays`.

Saving and Exporting
====================

* **UMA** - The depth of every lattice point is saved with the keys of the lattice.  The pivot depth and the surface are saved with the rest of the state of the editor.  See :doc:`/files/uma`.
* **CMO3 and MOC3** - These formats have no depth.  The lattice is written as it is seen from the front and the warp still moves the art in the exported file.  The export report names the warps whose depth was left out.  See :doc:`/files/export_notices`.

Current Limitations
===================

* A rotate in depth and To Shape work in Pose Mode only.
* Only the lattice points of a warp deformer have depth.  Mesh vertices and rotation deformers do not.
* A CMO3 or a MOC3 does not keep depth, so a puppet that is exported and imported again has flat lattices.
* The keys :kbd:`X`, :kbd:`Z`, and :kbd:`T`, and the wheel, cannot be rebound for a rotate.

.. seealso::

	* :doc:`/rigging/posing_warps`
	* :doc:`/rigging/deformers`
	* :doc:`/rigging/keyforms`
	* :doc:`/modelling/transforming`
	* :doc:`/areas/viewport_2d/overlays`
	* :doc:`/interface/operation_strip`
