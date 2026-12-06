**************************
Snapping and the 2D Cursor
**************************

Snapping moves the selection or the cursor to an exact position, such as the grid, the cursor, or the active element.  The 2D cursor is a marker that is used as a snapping target and as a pivot.  See :doc:`/interface/pie_menus` for the Snap pie.

What Umamo Snapping Is
======================

Snapping in Umamo is done with commands.  A snap happens once when it is chosen: The selection or the cursor jumps to the target and stays there.  Unlike many other programs, nothing snaps during a drag.  To put a vertex on the grid, move it close and then use :guilabel:`Selection to Grid`.

There are eight snaps in the 2D Viewport and seven in the UV Editor.  They are in the Snap pie on :kbd:`Shift-S`, the snap menu in the header of the area, and the command palette.

.. figure:: /images/modelling/snap_pie.png

	The Snap pie in the 2D Viewport.

2D Viewport Snap
================

Four snaps move the 2D cursor and four move the selection.

.. list-table::
	:header-rows: 1

	* - Snap
	  - Description
	* - :guilabel:`Cursor to World Origin`
	  - Moves the cursor to the world origin, where the X and Z axes cross.
	* - :guilabel:`Cursor to Selected`
	  - Moves the cursor to the median of the selection.
	* - :guilabel:`Cursor to Active`
	  - Moves the cursor to the active element or the active object.
	* - :guilabel:`Cursor to Grid`
	  - Moves the cursor to the nearest line of the grid.
	* - :guilabel:`Selection to Grid`
	  - Moves each selected point to the nearest line of the grid.  Each point is snapped separately, so the shape of the selection can change.
	* - :guilabel:`Selection to Cursor`
	  - Moves every selected point onto the cursor.
	* - :guilabel:`Selection to Cursor (Keep Offset)`
	  - Moves the selection as a whole so that its median is on the cursor.  The shape of the selection is kept.
	* - :guilabel:`Selection to Active`
	  - Moves the selection onto the active element.  Does nothing if there is no active element.

In **Object Mode** the selection snaps move each selected object by its center.  With Keep Offset, the median of the centers is moved to the cursor.  As with any transform of an object, they only work at the default pose.  See :doc:`/modelling/transforming`.

In **Edit Mode** and **Pose Mode** the snaps move the selected vertices or lattice points.  A selected edge or face counts as its vertices.

Snapping the selection is an undo step.  Snapping the cursor is not recorded in the undo history.

The snaps act on the 2D Viewport under the pointer, and the grid snaps use the grid of that viewport.  Only :guilabel:`Cursor to World Origin` works without a viewport under the pointer.  The others do nothing when the pointer is somewhere else, such as over the command palette, so use the pie or the snap menu in the header.

UV Editor Snap
==============

Over the UV Editor the same shortcut opens the UV Snap pie, which has seven snaps.  They use the **UV cursor**, a marker on the page.

.. list-table::
	:header-rows: 1

	* - Snap
	  - Description
	* - :guilabel:`Selection to Pixels`
	  - Snaps the selection to whole pixels of the texture.
	* - :guilabel:`Selection to Grid`
	  - Snaps the selection to the nearest line of the grid, in texels.
	* - :guilabel:`Selection to Cursor`, :guilabel:`Selection to Cursor (Keep Offset)`
	  - The same as in the viewport, using the UV cursor.
	* - :guilabel:`Cursor to Pixels`, :guilabel:`Cursor to Selected`, :guilabel:`Cursor to Grid`
	  - Move the UV cursor.

In Edit Mode the snaps move texture coordinates.  In Object Mode they move placed art, which is the art on an atlas page.  In Pose Mode the UV Editor is view-only and has no UV Snap pie.  See :doc:`/editors/uv_editor/editing` and :doc:`/editors/uv_editor/placement`.

The Grid
========

The snaps use the grid of the area.  A grid has a **scale**, the distance between its major lines, and **subdivisions**, the number of cells that each major cell is split into.  The snaps use the **minor** lines, which are spaced at the scale divided by the subdivisions and start at the world origin.

By default the 2D Viewport has a scale of 100 world units and 10 subdivisions, so its snap step is 10 units.  The UV Editor has a scale of 256 texels and 8 subdivisions, so its snap step is 32 texels.  The defaults are set in the :guilabel:`Viewport` category of the Settings window and can be changed for a single area in its viewport overlays.  See :doc:`/editors/viewport_2d/overlays` and :doc:`/interface/settings`.

Turning the grid overlay off hides the lines, but does not change the snaps.

The 2D Cursor
=============

The 2D cursor is a marker on the canvas that is measured from the world axes.  The :guilabel:`2D Cursor` pivot rotates and scales around it, and the snaps move the selection to it or move it to the selection.

* :kbd:`Shift`-right-click - Places the cursor under the pointer.
* **Cursor snaps** - The four snaps that start with Cursor move it to an exact position.
* **Sidebar** - The :guilabel:`View` tab shows its X and Z position and takes a typed value.  See :doc:`/editors/viewport_2d/sidebar`.

Until the cursor is placed it is not drawn and is treated as being at the world origin.  The :guilabel:`2D Cursor` overlay hides the marker, but the pivot and the snaps still use it.  Moving the cursor is not recorded in the undo history.

The UV Editor has its own cursor, measured in pixels on the page.  It is placed in the same way and shown in the sidebar of the UV Editor.

Current Limitations
===================

* Nothing snaps during a drag.  Move first and then snap.
* The selection cannot be snapped to the vertices or edges of other objects.  The targets are the grid, the cursor, the active element, and the median of the selection.
* The snaps need the pointer over the viewport that they act in.  In Object Mode they also need the default pose.

.. seealso::

	* :doc:`/interface/pie_menus`
	* :doc:`/modelling/transforming`
	* :doc:`/editors/viewport_2d/overlays`
	* :doc:`/editors/uv_editor/editing`
