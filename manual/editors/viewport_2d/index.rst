***********
2D Viewport
***********

The 2D Viewport shows the puppet model and is where all the primary editing interaction occurs.  You can select objects and move them, edit the vertices of a mesh, shape the lattice of a warp deformer, and pose the rig.

.. toctree::
	:maxdepth: 1

	navigation
	overlays
	sidebar

Layout
======

* **Header** - A strip across the top with the mode and the editing controls.  See `Header Controls`_.
* **Toolbar** - A column of tools at the left edge.  See `Toolbar`_.
* **Sidebar** - Panels at the right edge that are closed by default.  See :doc:`/editors/viewport_2d/sidebar`.
* **HUD** - The active object at the top left, the zoom at the bottom left, and a badge at the top center during a transform.  See `HUD`_.
* **Operation strip** - Appears at the bottom left after an operation has run.

.. figure:: /images/editors/viewport_layout.png

	The parts of the 2D Viewport with labels.

Header Controls
===============

The controls below are listed from left to right.  If the header is too narrow, the controls that do not fit move into an overflow menu at its end.

Editor Mode
-----------

Switches between :guilabel:`Object Mode`, :guilabel:`Edit Mode`, and :guilabel:`Pose Mode`.  :kbd:`Tab` toggles Edit Mode and :kbd:`Ctrl-Tab` toggles Pose Mode.  See :doc:`/modeling/modes`.

The mode applies to the whole puppet, so every 2D Viewport and UV Editor changes mode together.

Select Mode
-----------

Three buttons that choose whether vertices, edges, or faces are selected in Edit Mode and Pose Mode.  The shortcuts are :kbd:`1`, :kbd:`2`, and :kbd:`3`.  Not shown in Object Mode.  See :doc:`/modeling/selecting`.

Transform Pivot Point
---------------------

Chooses the pivot for rotating and scaling: :guilabel:`Median Point`, :guilabel:`Individual Origins`, :guilabel:`Active Element`, or :guilabel:`2D Cursor`.  Also available as the Pivot Point pie on :kbd:`Period`.  See :doc:`/interface/pie_menus`.

Snap
----

Opens the snap menu with entries that move the 2D cursor and entries that move the selection.  Also available as the Snap pie on :kbd:`Shift-S`.  See :doc:`/modeling/snapping`.

Proportional Editing
--------------------

Shown in Edit Mode and Pose Mode.  The button toggles proportional editing, the same as :kbd:`O`.  The arrow next to it opens a panel with :guilabel:`Connected Only`, the falloff curves, and :guilabel:`Proportional Size`.  See :doc:`/modeling/proportional_editing`.

Viewport Overlays
-----------------

A button that shows or hides all overlays of the area and an arrow that opens the list of overlays.  See :doc:`/editors/viewport_2d/overlays`.

.. admonition:: Screenshot needed
	:class: screenshot-needed

	:Show: The 2D Viewport's header in Edit Mode, with the mode list, the three select mode buttons, the pivot, snap, and proportional buttons, and the overlays buttons.
	:Setup: Open a model and enter Edit Mode.
	:Crop: The header only, at about 700 pixels wide.
	:Save as: ``images/editors/viewport_header.png``
	:Caption: The header of the 2D Viewport in Edit Mode.

Toolbar
=======

The toolbar has five buttons that start a tool or a transform:

.. list-table::
	:header-rows: 1

	* - Button
	  - Shortcut
	  - Does
	* - :guilabel:`Box Select`
	  - :kbd:`B`
	  - Drag a box to select what it encloses.
	* - :guilabel:`Circle Select`
	  - :kbd:`C`
	  - Paint over elements to select them.  :kbd:`NumpadAdd` and :kbd:`NumpadSubtract` change the brush size.
	* - :guilabel:`Grab Vertices`
	  - :kbd:`G`
	  - Moves the selection.
	* - :guilabel:`Rotate Vertices`
	  - :kbd:`R`
	  - Rotates the selection around the pivot point.
	* - :guilabel:`Scale Vertices`
	  - :kbd:`S`
	  - Scales the selection around the pivot point.

Despite their names, the three transform buttons work on whole objects in Object Mode and on lattice points in Pose Mode.  See :doc:`/modeling/transforming`.

:kbd:`T` toggles the toolbar for the area under the pointer.  :guilabel:`Show Toolbar by Default` in :doc:`/interface/settings` sets whether new areas show it.

Selecting in Object Mode
========================

In Object Mode whole objects are selected: drawables by their art and warp deformers by their lattice.

* **Click** - Selects the object and replaces the selection.
* :kbd:`Shift`-click or :kbd:`Ctrl`-click - Adds the object to the selection or removes it.
* **Click on empty canvas** - Clears the selection, unless :kbd:`Shift` is held.
* :kbd:`Alt`-click - Opens a list of the objects that overlap under the pointer to choose from.
* **Drag** - Selects the objects inside the box.  :kbd:`Shift` adds to the selection.
* :kbd:`Shift`-right-click - Places the 2D cursor.

Objects that are hidden or not selectable are skipped.  :kbd:`A` selects all, :kbd:`Ctrl-I` inverts the selection, and :kbd:`Escape` clears it.  See :doc:`/modeling/selecting`.

Context Menu
============

Right-click in the viewport to open a menu of common commands for the current mode.  Entries that open a pie show its choices as a submenu.

.. figure:: /images/editors/viewport_context_menu.png

	The context menu in Edit Mode.

Object Mode
-----------

:guilabel:`Duplicate`, :guilabel:`Toggle Visibility`, :guilabel:`Snap`, :guilabel:`Generate Mesh from Art`, :guilabel:`Generate Quad Mesh`, :guilabel:`Create Warp Deformer`, and :guilabel:`Frame Selected`.

Edit Mode
---------

:guilabel:`Merge Vertices`, :guilabel:`Connect Vertices`, :guilabel:`Duplicate`, :guilabel:`Select All`, :guilabel:`Invert Selection`, :guilabel:`Select Linked`, :guilabel:`Snap`, :guilabel:`Generate Mesh from Art`, :guilabel:`Generate Quad Mesh`, :guilabel:`Subdivide Lattice`, and :guilabel:`Frame Selected`.

Pose Mode
---------

:guilabel:`Insert Keyframe`, :guilabel:`Delete Keyframe`, :guilabel:`Insert Key by Type`, :guilabel:`Clear Pose Edits`, :guilabel:`Select All`, :guilabel:`Invert Selection`, :guilabel:`Snap`, and :guilabel:`Frame Selected`.

Rip and Vertex Slide are not in the menu because they depend on the position of the pointer.

Pie Menus
=========

Four pie menus open in the viewport: Pivot Point on :kbd:`Period`, Snap on :kbd:`Shift-S`, Merge on :kbd:`M` in Edit Mode, and Insert Key on :kbd:`K` in Pose Mode.  See :doc:`/interface/pie_menus`.

HUD
===

* **Active object** - At the top left.  Shows the active drawable as ``Part | Name`` with its parent deformer below it.  For a warp deformer it shows the deformer, its part, and its parent deformer.
* **Zoom** - At the bottom left, as a percentage.
* **Operator badge** - At the top center during a transform.  Shows the transform, the locked axis if any, and whether proportional editing is in use.

The active object and zoom can be hidden with the :guilabel:`General Information` overlay.  The badge is always shown.

The 2D Cursor
=============

The 2D cursor is a marker on the canvas that can be used as a pivot and as a snapping target.  Until it is placed it is not drawn and is treated as being at the world origin.

To place it, use :kbd:`Shift`-right-click, the cursor entries of the Snap menu, or the :guilabel:`View` tab of the sidebar.  Moving the cursor is not recorded in the undo history.  See :doc:`/editors/viewport_2d/sidebar`.

Operation Strip
===============

After an operation such as a grab, a merge, or a mesh generation, its settings appear at the bottom left of the viewport.  See :doc:`/interface/operation_strip`.

Editor Shortcuts
================

These are the shortcuts of the default keymap for the 2D Viewport.  The full lists for all three keymaps are in :doc:`/appendices/default_shortcuts`.

.. list-table::
	:header-rows: 1

	* - Shortcut
	  - Command
	* - :kbd:`Tab`, :kbd:`Ctrl-Tab`
	  - Toggle Edit Mode, Toggle Pose Mode
	* - :kbd:`G`, :kbd:`R`, :kbd:`S`
	  - Grab, Rotate, and Scale
	* - :kbd:`B`, :kbd:`C`, :kbd:`Shift-B`
	  - Box Select, Circle Select, Zoom Region
	* - :kbd:`A`, :kbd:`Ctrl-I`
	  - Select All, Invert Selection
	* - :kbd:`1`, :kbd:`2`, :kbd:`3`
	  - Vertex, Edge, and Face Select Mode
	* - :kbd:`L`, :kbd:`Ctrl-L`
	  - Select Linked under Cursor, Select Linked
	* - :kbd:`Alt-Q`
	  - Switch Editing Object
	* - :kbd:`H`
	  - Toggle Visibility
	* - :kbd:`Shift-D`
	  - Duplicate
	* - :kbd:`M`, :kbd:`J`, :kbd:`V`, :kbd:`Shift-V`
	  - Merge Vertices, Connect Vertices, Rip, Vertex Slide
	* - :kbd:`Shift-M`
	  - Generate Mesh from Art
	* - :kbd:`O`, :kbd:`Alt-O`
	  - Toggle Proportional Editing, Toggle Proportional Connected Only
	* - :kbd:`Period`, :kbd:`Shift-S`
	  - Pivot Point pie, Snap pie
	* - :kbd:`I`, :kbd:`Alt-I`, :kbd:`K`
	  - Insert Keyframe, Delete Keyframe, Insert Key by Type
	* - :kbd:`T`, :kbd:`N`
	  - Toggle Toolbar, Toggle Sidebar
	* - :kbd:`Shift-Alt-Z`
	  - Toggle Overlays
	* - :kbd:`Ctrl-0`, :kbd:`Home`, :kbd:`NumpadDecimal`, :kbd:`Ctrl-1`
	  - Fit View, Frame All, Frame Selected, Actual Size

.. seealso::

	* :doc:`/editors/viewport_2d/navigation`
	* :doc:`/editors/viewport_2d/overlays`
	* :doc:`/modeling/modes`
	* :doc:`/modeling/selecting`
	* :doc:`/interface/pie_menus`
	* :doc:`/interface/operation_strip`
