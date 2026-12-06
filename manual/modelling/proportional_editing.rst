********************
Proportional Editing
********************

Proportional editing moves, rotates, or scales the vertices near the selection along with it, with less effect the farther away they are.  For example, moving one vertex of a cheek also moves the vertices around it, so the change blends into the rest of the mesh.

It works with Grab, Rotate, and Scale in Edit Mode and Pose Mode, on vertices and on lattice points.  It is not available in Object Mode.  The UV Editor has it too.  See :doc:`/editors/uv_editor/editing`.

.. video:: /images/modelling/proportional.mp4
	:caption: Proportional editing during a grab.
	:autoplay:
	:loop:
	:muted:

Enabling It
===========

Proportional editing is toggled with:

* :kbd:`O` with the pointer over the viewport.
* The proportional editing control in the header.  Its button toggles proportional editing, and the dropdown beside it has :guilabel:`Connected Only`, the falloff curves, and :guilabel:`Proportional Size`.
* :guilabel:`Toggle Proportional Editing` in the command palette.

A notice confirms the change.  During a transform, the badge at the top of the viewport also shows the falloff and the size, such as ``Proportional Smooth · 200``.

The settings in the dropdown can be changed while proportional editing is off.  They are kept when it is toggled and are saved into the puppet file.  Toggling it is not an undo step and only affects the next transform.

Falloff Curves
==============

The **falloff** is how the influence fades from full at the selection to nothing at the edge of the size.  There are eight curves and the default is :guilabel:`Smooth`.  Choose one in the dropdown in the header, with :guilabel:`Falloff` in the operation strip, or with :guilabel:`Proportional Falloff: Smooth` and the seven other commands like it in the command palette.

The table gives the influence halfway between the selection and the edge.  The closer it is to 1, the more the vertices far from the selection move.

.. list-table::
	:header-rows: 1

	* - Falloff
	  - Influence halfway
	  - Shape
	* - :guilabel:`Smooth`
	  - 0.5
	  - An S curve that is soft at the selection and at the edge.
	* - :guilabel:`Sphere`
	  - 0.87
	  - Stays high and falls away quickly at the edge, like a dome.
	* - :guilabel:`Root`
	  - 0.71
	  - Falls gently at first and steeply at the edge, and stays above a straight line.
	* - :guilabel:`Inverse Square`
	  - 0.75
	  - Flat at the selection and falls faster toward the edge.
	* - :guilabel:`Sharp`
	  - 0.25
	  - Falls steeply near the selection and flattens at the edge.
	* - :guilabel:`Linear`
	  - 0.5
	  - A straight line down to the edge.
	* - :guilabel:`Constant`
	  - 1
	  - No fade.  Everything inside the size moves as much as the selection.
	* - :guilabel:`Random`
	  - Between 0 and 0.5
	  - The linear falloff scaled by a random number between 0 and 1 for each vertex.  The number is always the same for the same vertex.

Proportional Size
=================

The **size** is how far the influence reaches from the selection.  It is a distance in pixels of the canvas from 1 to 100000.  The default is 200.

* **Wheel** - Changes the size during a transform.  Each step makes it 1.1 times larger or smaller.  A circle shows the size.
* :guilabel:`Proportional Size` - The field in the dropdown in the header.
* **Operation strip** - Changes the size after the transform.  See `Adjusting After the Fact`_.

The UV Editor has its own size, which is measured in texels.  See :doc:`/editors/uv_editor/editing`.

Connected Only
==============

By default the distance is measured in a straight line, so nearby vertices that are not joined to the selection are also moved, such as those of the other cheek or of a neighboring piece of art.  :guilabel:`Connected Only` measures the distance along the edges of the mesh instead, so the influence only spreads through geometry that is joined to the selection.  Use it for something like a finger that is close to the next one.

Toggle it with :kbd:`Alt-O`, the checkbox in the dropdown in the header, or :guilabel:`Toggle Proportional Connected Only` in the command palette.  A notice confirms the change.

Adjusting After the Fact
========================

After a transform is confirmed, the operation strip has four rows for proportional editing below the values of the transform: :guilabel:`Proportional Editing`, :guilabel:`Falloff`, :guilabel:`Proportional Size`, and :guilabel:`Connected Only`.  Changing one redoes the transform from where it started as part of the same undo step.  To view them click on the strip's title or press :kbd:`F9`.  See :doc:`/interface/operation_strip`.

Current Limitations
===================

Proportional editing does not apply to :guilabel:`Duplicate`, :guilabel:`Rip`, or :guilabel:`Vertex Slide`.  Duplicate and Rip start a Grab that ignores it, and Vertex Slide only moves one vertex.

.. seealso::

	* :doc:`/modelling/transforming`
	* :doc:`/interface/operation_strip`
	* :doc:`/editors/uv_editor/editing`
