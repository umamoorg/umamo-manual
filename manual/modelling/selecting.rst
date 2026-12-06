*********
Selecting
*********

Most commands act on the selection.  In Object Mode the selection is made of objects.  In Edit Mode and Pose Mode it is made of vertices, edges, faces, or lattice points.  See :doc:`/modelling/modes`.

Selecting in Object Mode
========================

In Object Mode whole objects are selected: drawables by their art and warp deformers by their lattice.

* **Click** - Selects the object and replaces the selection.  The object becomes the **active** object.
* :kbd:`Shift`-click or :kbd:`Ctrl`-click - Adds the object to the selection or removes it.
* **Click on empty canvas** - Clears the selection, unless :kbd:`Shift` is held.
* :kbd:`Alt`-click - Opens a list of the objects that overlap under the pointer to choose from.  See `Overlapping Objects`_.
* **Drag** - Selects the objects inside the box.  :kbd:`Shift` adds to the selection.

The active object is the one that the Properties area shows and that is named at the top left of the viewport.  Commands such as Toggle Visibility take their state from it.

Objects that are hidden, not selectable, or inside a hidden part are skipped.  The selection is shared with the Outliner.  Parts can only be selected in the Outliner.  See :doc:`/areas/outliner`.

Changing the selection is an undo step.  :kbd:`Escape` clears the selection in Object Mode.

Box Select
==========

.. admonition:: Reference
	:class: refbox

	:Menu: Toolbar
	:Shortcut: :kbd:`B`

Arms the box tool so that the next drag selects what is inside the box.  It works in every mode in the 2D Viewport and in Edit Mode in the UV Editor.

* **Object Mode** - Selects the objects inside the box.
* **Edit Mode** and **Pose Mode** - Selects the elements inside the box that match the select mode.

The new selection replaces the old one.  Hold :kbd:`Shift` when releasing to add to it instead.  The tool is disarmed after one drag or by a right-click.

Dragging from empty canvas draws the same box without arming the tool.

.. video:: /images/modelling/box_select.mp4
	:caption: Selecting with the box tool.
	:autoplay:
	:loop:
	:muted:

Circle Select
=============

.. admonition:: Reference
	:class: refbox

	:Menu: Toolbar
	:Shortcut: :kbd:`C`

Arms the circle brush.  A circle follows the pointer and everything that is painted over is selected.

* **Drag** - Adds to the selection.
* **Middle button drag** or :kbd:`Shift`-drag - Removes from the selection.
* **Wheel**, :kbd:`NumpadAdd`, and :kbd:`NumpadSubtract` - Change the size of the circle.  The commands are :guilabel:`Grow Circle Radius` and :guilabel:`Shrink Circle Radius`.
* **Right-click**, :kbd:`Escape`, or :kbd:`Enter` - Disarms the brush.

The brush stays armed after a stroke, and each stroke is an undo step.  It works in every mode in the 2D Viewport and in Edit Mode in the UV Editor.

.. video:: /images/modelling/circle_select.mp4
	:caption: Painting a selection with the circle brush.
	:autoplay:
	:loop:
	:muted:

Select All, Invert, and Clear
=============================

These act on everything that the mode can select: every selectable object in Object Mode, and every element of the objects being edited in Edit Mode and Pose Mode.

Select All
----------

.. admonition:: Reference
	:class: refbox

	:Menu: :menuselection:`Select --> Select All`
	:Shortcut: :kbd:`A`

Selects everything.

Invert Selection
----------------

.. admonition:: Reference
	:class: refbox

	:Menu: :menuselection:`Select --> Invert Selection`
	:Shortcut: :kbd:`Ctrl-I`

Selects what is not selected and deselects what is.

Clear Selection
---------------

.. admonition:: Reference
	:class: refbox

	:Command palette: :guilabel:`Clear Selection`

Deselects everything.  It has no default shortcut.  Clicking on empty canvas clears the selection in every mode, and :kbd:`Escape` clears it in Object Mode.

Select All of Type
------------------

.. admonition:: Reference
	:class: refbox

	:Mode: Object Mode
	:Menu: :menuselection:`Select --> Select All of Type`

Replaces the selection with every selectable object of one kind: :guilabel:`Parts`, :guilabel:`Drawables`, :guilabel:`Warp Deformers`, or :guilabel:`Rotation Deformers`.  The active object stays active if it is of that kind.

Invert Selection of Type
------------------------

.. admonition:: Reference
	:class: refbox

	:Mode: Object Mode
	:Menu: :menuselection:`Select --> Invert Selection of Type`

Inverts the selection among the objects of one kind.  Selected objects of the other kinds stay selected.

The entries of the Select menu are also in the :guilabel:`Select` submenu of the 2D Viewport's context menu.  In the command palette each kind has a command of its own, such as :guilabel:`Select All Warp Deformers` or :guilabel:`Invert Part Selection`.  They have no default shortcut.

Mesh Select Modes
=================

In Edit Mode and Pose Mode the select mode sets which kind of element is selected by clicking, box selecting, and circle selecting.

.. list-table::
	:header-rows: 1

	* - Select mode
	  - Shortcut
	  - Selects
	* - Vertex
	  - :kbd:`1`
	  - Single vertices.
	* - Edge
	  - :kbd:`2`
	  - Edges, which are the lines between two vertices.
	* - Face
	  - :kbd:`3`
	  - Faces.  Meshes only have triangles, so a face is always a triangle.

The three buttons are in the headers of the 2D Viewport and the UV Editor.  The select mode is shared by every area.

Changing the select mode converts the selection.  Changing to vertices keeps every vertex that the selection covered.  Changing to edges or faces keeps only the edges or faces whose vertices are all selected.  The active element is cleared when changing mesh selection modes.

Clicking and box selecting work as they do in Object Mode: a click replaces the selection, :kbd:`Shift`-click or :kbd:`Ctrl`-click toggles an element, and a click on empty canvas clears the selection.  The last clicked element is the **active** element, which is used by commands such as Vertex Slide and by the :guilabel:`Active Element` pivot.

Some commands need a particular select mode.  Merge Vertices and Connect Vertices only work in vertex select mode, and Rip is not available in face select mode.  See :doc:`/modelling/meshes`.

Select Linked
=============

A mesh can be made of several separate pieces, such as a sleeve and a hand.  A piece is a set of vertices that are joined by edges.  The Select Linked commands add whole pieces to the selection in the current select mode.

Select Linked under Cursor
--------------------------

.. admonition:: Reference
	:class: refbox

	:Mode: Edit Mode, Pose Mode
	:Command palette: :guilabel:`Select Linked under Cursor`
	:Shortcut: :kbd:`L`

Selects the whole piece of mesh under the pointer.  The pointer must be over an element of the mesh in the viewport or the UV Editor.

Select Linked
-------------

.. admonition:: Reference
	:class: refbox

	:Mode: Edit Mode, Pose Mode
	:Menu: Context menu
	:Shortcut: :kbd:`Ctrl-L`

Extends the selection to the whole piece that each selected element belongs to.  For example, select one vertex of a sleeve and press :kbd:`Ctrl-L` to select the whole sleeve.

In the UV Editor a piece is a UV island.  See :doc:`/areas/uv_editor/editing`.

Overlapping Objects
===================

Art is stacked, so several objects are often under the same point.  In Object Mode, :kbd:`Alt`-click opens a list of the objects under the pointer, each with its part in brackets.  If there is only one object, it is selected.

In Edit Mode and Pose Mode a click only selects elements of the objects being edited.  Use Switch Editing Object to edit a different object without leaving the mode.

Switch Editing Object
---------------------

.. admonition:: Reference
	:class: refbox

	:Mode: Edit Mode, Pose Mode
	:Command palette: :guilabel:`Switch Editing Object`
	:Shortcut: :kbd:`Alt-Q`

Makes the object under the pointer the one that is being edited: a drawable in Edit Mode or a warp deformer in Pose Mode.  If several drawables overlap under the pointer, a list opens to choose from.

The pointer must be over the object when the shortcut is pressed.

Current Limitations
===================

* Parts cannot be selected in the viewport.  Select them in the Outliner.
* Rotation deformers cannot be edited in Edit Mode.
* Changing the selection dismisses the operation strip of the last operation, because selecting is an undo step.  Adjust an operation before selecting something else.  See :doc:`/interface/operation_strip`.

.. seealso::

	* :doc:`/modelling/modes`
	* :doc:`/areas/outliner`
	* :doc:`/areas/viewport_2d/overlays`
	* :doc:`/areas/uv_editor/editing`
