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

Surrounding the puppet the viewport has:

* **The header**, a strip across the top, with the mode and the editing controls.  See `Header Controls`_.
* **The toolbar**, a short column of tools floating at the left edge.  See `Toolbar`_.
* **The sidebar**, floating at the right edge.  It has a thin pull tab to open it when closed.  See :doc:`/editors/viewport_2d/sidebar`.
* **The HUD**: a chip at the top left that names the active object, a percentage at the bottom left shows the zoom level, and a badge at the top center while a transform is in progress.  See `HUD`_.
* **The operation strip**, at the bottom left, after an operation has run.

.. figure:: /images/editors/viewport_layout.png

	The parts of the 2D Viewport with labels.

Header Controls
===============

The header has, from left to right, the controls below.  Where there is not enough room for all of them the controls that do not fit overflow into in a menu at the end of the header.

Editor Mode
-----------

The first control from the left, after the area type selector, changes the mode of the editor.  Its list has :guilabel:`Object Mode`, :guilabel:`Edit Mode`, and :guilabel:`Pose Mode`.  The editor mode determines what kind of actions you can take and sets the editing flow.  :kbd:`Tab` toggles Edit Mode, and :kbd:`Ctrl-Tab` toggles Pose Mode.  See :doc:`/modeling/modes`.

Changing the editor mode is global across the application and changes the editing mode of the 2D Viewport and UV Editor matching.

Select Mode
-----------

When in Edit Mode there is a three member selection toggle on the left side of the header for Vertices, Edges, and Faces.  Press :kbd:`1`, :kbd:`2`, and :kbd:`3` respectively to toggle through the selection modes.  See :doc:`/modeling/selecting`.

Transform Pivot Point
---------------------

Centered in the header the leftmost button controls the current pivot point selection and its icon changes to shown the current setting.   Clicking on it will open a toggle group of pivots including :guilabel:`Median Point`, :guilabel:`Individual Origins`, :guilabel:`Active Element`, and :guilabel:`2D Cursor`.  These are the same choices that are accessible from :guilabel:`Pivot Point` pie when pressing :kbd:`Period`.  See :doc:`/interface/pie_menus`.

Snap
----

The second control in the middle header button group opens the snap menu that will move the 2D cursor or the current selection to another location.
A magnet button that opens the snap menu: four entries that move the 2D cursor, and, after a rule, four that move the selection.  These are the same choices that are accessible from :guilabel:`Snap` pie when pressing :kbd:`Shift-S`.  See :doc:`/modeling/snapping`.

Proportional Editing
--------------------

The rightmost control in the middle header button group controls proportional editing and is split into two parts.  The left button toggles proportional editing which can also be toggled by pressing :kbd:`O`.  The right dropdown button opens a menu to change the the proportional falloff mode, whether proportional affects connected vertices only(:guilabel:`Connected Only`), and the size of the brush(:guilabel:`Proportional Size`).  The dropdown button will show the glyph of the current proportional falloff mode.  See :doc:`/modeling/proportional_editing`.

Viewport Overlays
-----------------

The rightmost control at the end of the header is combination button and dropdown menu.  Clicking on the button toggles all viewport overlays and clicking on the arrow opens a menu that shows all of the viewport overlay settings.  See :doc:`/editors/viewport_2d/overlays`.

.. figure:: /images/editors/viewport_header.png

	The header of the 2D Viewport in Edit Mode.
.. admonition:: Screenshot needed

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
	  - Turns the selection about the pivot point.
	* - :guilabel:`Scale Vertices`
	  - :kbd:`S`
	  - Scales the selection about the pivot point.

The names say vertices, but in Object Mode the same three buttons move, turn, and scale whole objects, and in Pose Mode they work on lattice points.  A button is lit while its tool or transform is in progress.  See :doc:`/modeling/transforming`.

The toolbar is shown at first.  :kbd:`T` hides it and shows it again for the area under the pointer, and :guilabel:`Show Toolbar by Default` in :doc:`/interface/settings` sets what a new area does.

Selecting in Object Mode
========================

In Object Mode a click works on whole objects: the art of a drawable, or the lattice of a warp deformer.

* **Click** an object to select it.  It replaces the selection.
* **Shift-click** (or :kbd:`Ctrl`-click) adds the object, or removes it if it is selected already.
* **Click on empty canvas** clears the selection.  With :kbd:`Shift` held it leaves the selection as it is.
* **Alt-click** picks among objects that overlap at that spot.  When there is more than one, a list opens with the name of each object and its part in brackets.  When there is one, it is selected.
* **Drag** a box to select the objects it encloses.  :kbd:`Shift` adds to the selection.
* **Shift-right-click** places the 2D cursor.

Objects that are hidden or marked as not selectable are skipped by every one of these.  :kbd:`Escape` clears the selection in Object Mode.  :kbd:`A` selects all, and :kbd:`Ctrl-I` inverts the selection.  See :doc:`/modeling/selecting`.

Context Menu
============

A right-click on the viewport, when no gesture is in progress, opens a menu of the common commands of the mode, each with its shortcut.  A menu entry that cannot be used right now is greyed out.  Entries that open a pie show its choices as a submenu.

.. figure:: /images/editors/viewport_context_menu.png

	The context menu in Edit Mode.

Object Mode
-----------

:guilabel:`Duplicate`, :guilabel:`Toggle Visibility`, :guilabel:`Snap`, :guilabel:`Generate Mesh from Art`, :guilabel:`Generate Quad Mesh`, :guilabel:`Create Warp Deformer`, and :guilabel:`Frame Selected`.

Edit Mode
---------

:guilabel:`Merge Vertices` (a submenu), :guilabel:`Connect Vertices`, :guilabel:`Duplicate`, :guilabel:`Select All`, :guilabel:`Invert Selection`, :guilabel:`Select Linked`, :guilabel:`Snap`, :guilabel:`Generate Mesh from Art`, :guilabel:`Generate Quad Mesh`, :guilabel:`Subdivide Lattice`, and :guilabel:`Frame Selected`.

Pose Mode
---------

:guilabel:`Insert Keyframe`, :guilabel:`Delete Keyframe`, :guilabel:`Insert Key by Type` (a submenu), :guilabel:`Clear Pose Edits`, :guilabel:`Select All`, :guilabel:`Invert Selection`, :guilabel:`Snap`, and :guilabel:`Frame Selected`.

Rip and Vertex Slide are not in the menu, because they depend on where the pointer is, and from a menu the pointer is on the menu.

Pie Menus
=========

Four pies open over the viewport: Pivot Point on :kbd:`Period`, Snap on :kbd:`Shift-S`, Merge on :kbd:`M` in Edit Mode, and Insert Key on :kbd:`K` in Pose Mode.  They open under the pointer and pick by direction.  See :doc:`/interface/pie_menus`.

HUD
===

The text and chips drawn over the viewport do not take clicks.

* The **active object chip**, at the top left, names the active drawable with its part, as ``Part | Name``, and the deformer that is its parent below it.  For an active warp deformer it names the deformer, its part, and its parent deformer.  The names are shown as they are in the puppet.
* The **zoom readout**, at the bottom left, is the zoom as a percentage.  100% is one pixel of the canvas for each pixel of the screen.
* The **operator badge**, at the top center, shows while a transform is in progress, in the area where it started.  It names the transform, the axis if one is locked with :kbd:`X` or :kbd:`Z`, and the proportional editing in use.

The chip and the readout belong to the General Information overlay.  The badge is feedback, and always shows.

The 2D Cursor
=============

The 2D cursor is a marker on the canvas.  The :guilabel:`2D Cursor` pivot turns about it, and the snap commands move things to it and it to things.  It is not drawn until it is placed, and an unplaced cursor counts as being at the world origin.

You place it with :kbd:`Shift`-right-click, with the cursor entries of the Snap menu or pie, or by typing its position in the :guilabel:`View` tab of the sidebar.  Moving it is not an undo step.  The overlay can hide it without removing it.  See :doc:`/editors/viewport_2d/sidebar`.

Operation Strip
===============

After an operation, such as a grab, a merge, or a mesh generation, its settings appear in a small card at the bottom left of the viewport.  See :doc:`/interface/operation_strip`.

Editor Shortcuts
================

These are the shortcuts of the default keymap that work over the 2D Viewport.  The commands for a mode do nothing in the others.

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

The full lists, for all three keymaps, are in :doc:`/appendices/default_shortcuts`.

.. seealso::

	* :doc:`/editors/viewport_2d/navigation`
	* :doc:`/editors/viewport_2d/overlays`
	* :doc:`/modeling/modes`
	* :doc:`/modeling/selecting`
	* :doc:`/interface/pie_menus`
	* :doc:`/interface/operation_strip`
