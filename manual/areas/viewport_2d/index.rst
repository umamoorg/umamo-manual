***********
2D Viewport
***********

The 2D Viewport shows the puppet model and is where all the primary editing interaction occurs.  You can select objects and move them, edit the vertices of a mesh, modify deformers, and pose the rig.

.. toctree::
	:maxdepth: 1

	navigation
	overlays
	sidebar

Layout
======

* **Header** - A strip across the top with the mode and the editing controls.  See `Header Controls`_.
* **Toolbar** - A column of tools at the left edge.  See `Toolbar`_.
* **Sidebar** - Sections at the right edge.  See :doc:`/areas/viewport_2d/sidebar`.
* **HUD** - The active object at the top left, the zoom at the bottom left, a badge at the top center during a transform, and a depth inset at the bottom right during a rotate in depth.  See `HUD`_.
* **Operation strip** - Appears at the bottom left after an operation has run.

.. figure:: /images/areas/viewport_layout.png

	The parts of the 2D Viewport with labels.

Header Controls
===============

The controls below are listed from left to right.  If the header is too narrow, the controls that do not fit move into an overflow menu at its end.

Editor Mode
-----------

The first control from the left, after the area type selector, changes the mode of the editor.  Its list has :guilabel:`Object Mode`, :guilabel:`Edit Mode`, and :guilabel:`Pose Mode`.  The editor mode determines what kind of actions you can take and sets the editing flow.  :kbd:`Tab` toggles Edit Mode, and :kbd:`Ctrl-Tab` toggles Pose Mode.  See :doc:`/modelling/modes`.

Changing the editor mode is global across the application and changes the editing mode of the 2D Viewport and UV Editor matching.

Select Mode
-----------

When in Edit Mode there is a three member selection toggle on the left side of the header for Vertices, Edges, and Faces.  Press :kbd:`1`, :kbd:`2`, and :kbd:`3` respectively to toggle through the selection modes.  See :doc:`/modelling/selecting`.

Transform Pivot Point
---------------------

Centered in the header the leftmost button controls the current pivot point selection and its icon changes to shown the current setting.   Clicking on it will open a toggle group of pivots including :guilabel:`Median Point`, :guilabel:`Individual Origins`, :guilabel:`Active Element`, and :guilabel:`2D Cursor`.  These are the same choices that are accessible from :guilabel:`Pivot Point` pie when pressing :kbd:`Period`.  See :doc:`/interface/pie_menus`.

Snap
----

The second control in the middle header button group opens the snap menu that will move the 2D cursor or the current selection to another location.
A magnet button that opens the snap menu: four entries that move the 2D cursor, and, after a rule, four that move the selection.  These are the same choices that are accessible from :guilabel:`Snap` pie when pressing :kbd:`Shift-S`.  See :doc:`/modelling/snapping`.

Proportional Editing
--------------------

The rightmost control in the middle header button group controls proportional editing and is split into two parts.  The left button toggles proportional editing which can also be toggled by pressing :kbd:`O`.  The right dropdown button opens a menu to change the the proportional falloff mode, whether proportional affects connected vertices only(:guilabel:`Connected Only`), and the size of the brush(:guilabel:`Proportional Size`).  The dropdown button will show the glyph of the current proportional falloff mode.  See :doc:`/modelling/proportional_editing`.

Viewport Overlays
-----------------

The rightmost control at the end of the header is combination button and dropdown menu.  Clicking on the button toggles all viewport overlays and clicking on the arrow opens a menu that shows all of the viewport overlay settings.  See :doc:`/areas/viewport_2d/overlays`.

.. figure:: /images/areas/viewport_header.png

	The header of the 2D Viewport in Edit Mode.

Toolbar
=======

The toolbar is the short collapsible column at the left edge.  Its five buttons start a tool or a transform with the same mechanisms as their shortcuts:

.. list-table::
	:header-rows: 1

	* - Button
	  - Shortcut
	  - Does
	* - :guilabel:`Box Select`
	  - :kbd:`B`
	  - Arms the box tool to drag and select.
	* - :guilabel:`Circle Select`
	  - :kbd:`C`
	  - Arms the circle brush which selects by painting.  Mouse scroll up and down along with :kbd:`NumpadAdd` and :kbd:`NumpadSubtract` change the brush size.
	* - :guilabel:`Grab Vertices`
	  - :kbd:`G`
	  - Moves the selection.
	* - :guilabel:`Rotate Vertices`
	  - :kbd:`R`
	  - Rotates the selection around the pivot point.
	* - :guilabel:`Scale Vertices`
	  - :kbd:`S`
	  - Scales the selection around the pivot point.

Despite their names, the three transform buttons work on whole objects in Object Mode and on lattice points in Pose Mode.  See :doc:`/modelling/transforming`.

:kbd:`T` toggles the toolbar for the area under the pointer.  :guilabel:`Toolbar`, under :guilabel:`Show by Default` in :doc:`/interface/settings`, sets whether new areas show it.  During a rotate in Pose Mode, :kbd:`T` changes the surface instead.  See :doc:`/rigging/depth_rotation`.

Selecting in Object Mode
========================

In Object Mode whole objects are selected: drawables by their art and warp deformers by their lattice.

* **Click** - Selects the object and replaces the selection.
* :kbd:`Shift`-click or :kbd:`Ctrl`-click - Adds the object to the selection or removes it.
* **Click on empty canvas** - Clears the selection, unless :kbd:`Shift` is held.
* :kbd:`Alt`-click - Opens a list of the objects that overlap under the pointer to choose from.
* **Drag** - Selects the objects inside the box.  :kbd:`Shift` adds to the selection.
* :kbd:`Shift`-right-click - Places the 2D cursor.

Objects that are hidden or not selectable are skipped.  :kbd:`A` selects all, :kbd:`Ctrl-I` inverts the selection, and :kbd:`Escape` clears it.  See :doc:`/modelling/selecting`.

Context Menu
============

Right-click in the viewport to open a menu of common commands for the current mode.  Entries that open a pie show its choices as a submenu.

.. figure:: /images/areas/viewport_context_menu.webp

	The context menu in Edit Mode.

Object Mode
-----------

:guilabel:`Duplicate`, :guilabel:`Toggle Visibility`, :guilabel:`Hide Unselected`, :guilabel:`Unhide All`, :guilabel:`Select`, :guilabel:`Snap`, :guilabel:`Generate Mesh from Art`, :guilabel:`Generate Quad Mesh`, :guilabel:`Create Warp Deformer`, and :guilabel:`Frame Selected`.

:guilabel:`Select` is a submenu with everything that the Select menu of the menu bar contains.  See :doc:`/interface/menus`.

.. figure:: /images/areas/viewport_context_menu_object.webp

	The context menu in Object Mode.

Edit Mode
---------

:guilabel:`Merge Vertices`, :guilabel:`Connect Vertices`, :guilabel:`Duplicate`, :guilabel:`Select`, :guilabel:`Snap`, :guilabel:`Generate Mesh from Art`, :guilabel:`Generate Quad Mesh`, :guilabel:`Subdivide Lattice`, and :guilabel:`Frame Selected`.

The :guilabel:`Select` submenu has :guilabel:`Select All`, :guilabel:`Invert Selection`, and :guilabel:`Select Linked`.

Pose Mode
---------

:guilabel:`Insert Key`, :guilabel:`Delete Key`, :guilabel:`Insert Key by Type`, :guilabel:`Clear Pose Edits`, :guilabel:`Select`, :guilabel:`Snap`, and :guilabel:`Frame Selected`.

The :guilabel:`Select` submenu has :guilabel:`Select All` and :guilabel:`Invert Selection`.

Rip and Vertex Slide are not in the menu because they depend on the position of the pointer.

Pie Menus
=========

Four pie menus open in the viewport: Pivot Point on :kbd:`Period`, Snap on :kbd:`Shift-S`, Merge on :kbd:`M` in Edit Mode, and Insert Key on :kbd:`K` in Pose Mode.  See :doc:`/interface/pie_menus`.

HUD
===

* **Active object** - At the top left.  Shows the active drawable as ``Part | Name`` with its parent deformer below it.  For a warp deformer it shows the deformer, its part, and its parent deformer.
* **Zoom** - At the bottom left, as a percentage.
* **Operator badge** - At the top center during a transform.  Shows the transform, the locked axis if any, and whether proportional editing is in use.  For a rotate in depth the axis reads ``About X`` or ``About Z``.
* **Depth inset** - At the bottom right while a rotate in Pose Mode turns about a locked axis.  It draws the pivot behind or in front of the art, over a line such as ``Depth 40 px · Cylinder``.  See :doc:`/rigging/depth_rotation`.

The active object and zoom can be hidden with the :guilabel:`General Information` overlay.  The badge is always shown.

The 2D Cursor
=============

The 2D cursor is a marker on the canvas that can be used as a pivot and as a snapping target.  Until it is placed it is not drawn and is treated as being at the world origin.

To place it, use :kbd:`Shift`-right-click, the cursor entries of the Snap menu, or the :guilabel:`View` tab of the sidebar.  Moving the cursor is not recorded in the undo history.  See :doc:`/areas/viewport_2d/sidebar`.

Operation Strip
===============

After an operation such as a grab, a merge, or a mesh generation, its settings appear at the bottom left of the viewport.  See :doc:`/interface/operation_strip`.

Shortcuts
=========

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
	* - :kbd:`H`, :kbd:`Shift-H`, :kbd:`Alt-H`
	  - Toggle Visibility, Hide Unselected, Unhide All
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
	  - Insert Key, Delete Key, Insert Key by Type
	* - :kbd:`T`, :kbd:`N`
	  - Toggle Toolbar, Toggle Sidebar
	* - :kbd:`Shift-Alt-Z`
	  - Toggle Overlays
	* - :kbd:`Ctrl-0`, :kbd:`Home`, :kbd:`NumpadDecimal`, :kbd:`Ctrl-1`
	  - Fit View, Frame All, Frame Selected, Actual Size

.. seealso::

	* :doc:`/areas/viewport_2d/navigation`
	* :doc:`/areas/viewport_2d/overlays`
	* :doc:`/modelling/modes`
	* :doc:`/modelling/selecting`
	* :doc:`/rigging/depth_rotation`
	* :doc:`/interface/pie_menus`
	* :doc:`/interface/operation_strip`
