********
Overlays
********

Overlays are the helpers drawn over the model, such as the grid, the axes, the wireframe, and the text in the corners.  Each one can be turned on and off per area and the settings are saved into the puppet file.

Show Overlays and Viewport Overlays
===================================

The overlay controls are at the end of the header of a 2D Viewport or UV Editor:

* :guilabel:`Show Overlays` - Shows or hides every overlay of the area at once.  Each overlay keeps its own setting.  The shortcut is :kbd:`Shift-Alt-Z`.
* :guilabel:`Viewport Overlays` - The arrow opens the list of overlays, each with a checkbox.

Hover over an entry in the list for a description.

.. figure:: /images/areas/viewport_overlays.webp

	The Viewport Overlays list.

Guides
======

Grid
----

The grid behind the model.  It has two fields:

:guilabel:`Scale`
	The distance between the major lines in world units, or in texels in the UV Editor.

:guilabel:`Subdivisions`
	How many minor lines divide each major cell.

An area uses the application's grid from the :guilabel:`Viewport` category in Settings until one of these fields is changed.  A reset button then appears next to :guilabel:`Scale` to go back to the application's grid.

X/Z Axis
--------

The lines through the world origin.  X is horizontal and Z is vertical.  Only in the 2D Viewport.

2D Cursor
---------

The marker of the 2D cursor, or of the UV cursor in the UV Editor.  Hiding the marker does not disable the cursor as a pivot or snapping target.  See :doc:`/areas/viewport_2d/index`.

Text
====

:guilabel:`General Information` shows the name of the active object and the zoom in the corners of the area.

Objects
=======

Only in the 2D Viewport.

Selection Tint
--------------

Tints the selected drawables, with a different tint for the active one.  The colors are set in the :guilabel:`Colors` category in Settings.

Deformers
---------

Shows the lattice of every warp deformer and makes them selectable in the viewport.  The lattices of selected deformers are always shown.  The lattice of a deformer that is hidden in the Outliner is not drawn.  Off by default.

:guilabel:`Opacity` sets how strongly the lattices are drawn.  At 0 they are not drawn and cannot be selected.

Geometry
========

Wireframe
---------

Draws the mesh of the drawables that are not being edited.  The mesh being edited in Edit Mode is always drawn.  Off by default.

:guilabel:`Opacity` sets how strongly the wireframe is drawn.

Cull Hidden
-----------

Hides the parts of the wireframe that are covered by drawables in front of them.  The mesh being edited is never culled.  On by default.

Lattice
=======

Only in the 2D Viewport.  These are for a warp lattice whose points have depth which are set by the Depth Rotation or To Shape commands.  See :doc:`/rigging/depth_rotation`.

Dim Back-Facing
---------------

Dims the cells of a warp lattice that face away from you.  On by default.

:guilabel:`Back-Facing Opacity` sets how strongly the back sides are drawn.  The default is 0.3.  At 0 they are hidden and cannot be selected.

.. video:: /images/shared/depth_rotation.mp4
	:caption: The back of a lattice, dimmed.
	:autoplay:
	:loop:
	:muted:

Toggle Commands
===============

Each overlay also has a command in the command palette that toggles it for the area under the pointer.  Only :guilabel:`Toggle Overlays` has a default shortcut, :kbd:`Shift-Alt-Z`.  The others can be given one in :guilabel:`Keybindings`.  See :doc:`/interface/keymap`.

* :guilabel:`Toggle Overlays`
* :guilabel:`Toggle Grid Overlay`
* :guilabel:`Toggle X/Z Axis Overlay`
* :guilabel:`Toggle 2D Cursor Overlay`
* :guilabel:`Toggle General Information Overlay`
* :guilabel:`Toggle Selection Tint Overlay`
* :guilabel:`Toggle Deformers Overlay`
* :guilabel:`Toggle Wireframe Overlay`
* :guilabel:`Toggle Wireframe Cull Hidden`
* :guilabel:`Toggle Dim Back-Facing`

Application Defaults and Colors
===============================

A new area has every overlay on except the wireframe and the deformers.  The application's grid is 100 world units with 10 subdivisions in the 2D Viewport and 256 texels with 8 subdivisions in the UV Editor.  It is set in the :guilabel:`Viewport` category of :menuselection:`Edit --> Settings…`.

The overlay colors are set in the :guilabel:`Colors` category.  See :doc:`/interface/settings`.

UV Editor Differences
=====================

The UV Editor does not have :guilabel:`X/Z Axis`, :guilabel:`Selection Tint`, :guilabel:`Deformers`, :guilabel:`Wireframe`, :guilabel:`Cull Hidden`, or :guilabel:`Dim Back-Facing`.  Its grid is in texels and the :guilabel:`Opacity` field under :guilabel:`Geometry` applies to the outlines of the islands.  See :doc:`/areas/uv_editor/index`.

.. seealso::

	* :doc:`/areas/viewport_2d/navigation`
	* :doc:`/areas/uv_editor/index`
	* :doc:`/interface/settings`
	* :doc:`/modelling/snapping`
	* :doc:`/rigging/depth_rotation`
