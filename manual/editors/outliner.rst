********
Outliner
********

The Outliner lists everything in the rig as a tree: the deformers, and the parts with the drawables and the parts inside them.  Use it to find an object by name, select it, hide it or make it unselectable, rename it, delete it, or move it to another parent.

.. admonition:: Screenshot needed
	:class: screenshot-needed

	:Show: The Outliner with the Puppet root open: the Armature with a couple of deformers, and a few parts, one of them open to show drawables and a sub-part.  One drawable selected.  The pointer and the eye columns visible, and one drawable hidden so that its row is dimmed and its eye struck through.
	:Setup: Open a model that has a warp deformer and a few parts, select a drawable, and hide another one.
	:Crop: The Outliner area, with its header.
	:Save as: ``images/editors/outliner.png``
	:Caption: The Outliner.

The Tree
========

Everything is under a single root, :guilabel:`Puppet`.

* The :guilabel:`Armature` comes first and holds the deformers, each nested inside its parent deformer.
* The **parts** and top level drawables follow in rig order.  Each part lists the drawables and parts inside it.

Each row has an arrow to open or close it, a small icon for what it is, and its name.  Only the root is open at first.  A closed part that has a selected object somewhere inside it is marked.

Selecting an object in another editor opens the branches above its row and scrolls to it.

The open branches, row filters, and shown columns are saved into the puppet file.

Header
======

The header has a search field in the middle and a filter button at the right end.  They only appear while a puppet is open.

Search
------

Shows only the rows whose name contains the search text, ignoring case, along with the branches above them.  Every branch is held open while searching.

If you clicked a row among the results, clearing the search brings the tree back with that row in view.  The search text is not saved into the puppet file.

Filters
-------

The filter button opens a list with two groups:

:guilabel:`Restriction Toggles`
	The :guilabel:`Selectable Column` and :guilabel:`Visibility Column` buttons show or hide those columns.

:guilabel:`Filters`
	The :guilabel:`Parts`, :guilabel:`Drawables`, and :guilabel:`Deformers` checkboxes choose which kinds of rows are listed.  With :guilabel:`Parts` off, drawables are listed directly under the root.

The button's icon changes while any kind of row is hidden.

Selecting Rows
==============

The selection is shared with the other editors.  An object that is not selectable in the viewport can still be selected here.

* **Click** - Selects the row and clears the rest.
* :kbd:`Ctrl`-click (:kbd:`Cmd` on macOS) - Adds the row to the selection or removes it.
* :kbd:`Shift`-click - Adds every visible row from the active row to the clicked row.

The last clicked row is the active one and its name is shown on the status bar.  The root and the Armature cannot be selected.

When a field in the Properties editor is waiting for you to pick a parent, clicking a row gives it to the field instead of selecting it.  See :doc:`/editors/properties/object_tab`.

Visibility and Selectability Columns
====================================

Two columns of icons are at the right end of each row:

* **Pointer** - Whether the object can be selected in the 2D Viewport.  Parts, drawables, and deformers have this.
* **Eye** - Whether the object is shown.  Only parts and drawables have this.

Click an icon to toggle it.  :kbd:`Shift`-click to apply the change to the row and everything under it.

Hiding a part hides everything inside it regardless of their own visibility.  See :doc:`/modeling/parts_and_drawables`.

Renaming
========

Double-click the name of a row, or choose :guilabel:`Rename` in the row menu, to rename it in place.  Press :kbd:`Enter` or click elsewhere to confirm and :kbd:`Escape` to cancel.  A blank name is ignored.  Renaming does not change the ID of the object.

Row Menu
========

Right-click a row to open its menu.  Right-clicking does not select the row.

.. admonition:: Screenshot needed
	:class: screenshot-needed

	:Show: The row menu of a part: Select Hierarchy, Toggle Visibility, Toggle Selectability, Rename, Create Warp Deformer, Delete, and Delete Hierarchy.
	:Setup: In Object Mode, right-click a part in the Outliner.
	:Crop: The row and the menu.
	:Save as: ``images/editors/outliner_row_menu.png``
	:Caption: The row menu of a part.

Select Hierarchy
----------------

Selects the row and everything under it, replacing the selection.  For a deformer this is its nested deformers, not the drawables that it deforms.  Also available in the command palette, where it expands the current selection.

Toggle Visibility
-----------------

.. admonition:: Reference
	:class: refbox

	:Menu: Outliner row menu
	:Shortcut: :kbd:`H`

Shows or hides a part or drawable.  The menu entry changes the clicked row.  The shortcut toggles the active object and sets the rest of the selection to match.

Toggle Selectability
--------------------

Toggles whether the object can be selected in the viewport.

Create Warp Deformer
--------------------

.. admonition:: Reference
	:class: refbox

	:Mode: Object Mode
	:Menu: Outliner row menu, Context menu

Wraps the selection in a new warp deformer.  This uses the selection, not the row that was right-clicked.  It includes selected drawables that have a mesh, every drawable inside a selected part, and selected deformers.  The rows, columns, and margin of the deformer can then be adjusted in the operation strip.  See :doc:`/rigging/deformers` and :doc:`/interface/operation_strip`.

Delete
------

Deletes the row immediately without confirmation.

* **Part** - The contents of the part are kept and move up into its parent.
* **Deformer** - The deformers and drawables directly under it move to its parent and keep their rest position.  A notice is shown if any of them could not keep its position.
* **Drawable** - The drawable is deleted.

Delete Hierarchy
----------------

Deletes a part along with everything inside it.

Drag and Drop Reparenting
=========================

Press and hold a row for a moment to pick it up, then drag it to another row.  An indicator shows where it will land.  Press :kbd:`Escape` while dragging to cancel.

* Drop on the top or bottom edge of a row to place the dragged row before or after it.
* Drop on the middle of a part or deformer to make the dragged row its last child.

Parts and drawables can only be moved among parts, and deformers among deformers.  To change the parent deformer of a drawable, use the Properties editor.  See :doc:`/editors/properties/object_tab`.

Keep in Place
=============

After a deformer is moved under a different parent, the operation strip shows a :guilabel:`Keep in Place` checkbox that is on by default.

* **On** - The deformer keeps its rest position and its keyed motion under the new parent.
* **Off** - The deformer keeps its values and follows the new parent.

A notice is shown if the position could not be kept.  See :doc:`/interface/operation_strip`.

Hover Preview and Dimmed Rows
=============================

Hover over a drawable or part row for a moment to see a preview of its art.

A row is dimmed when its object is hidden or when it is a part marked as a guide image.  Dimmed rows can still be selected.  See :doc:`/editors/properties/data_tab` for the guide image setting.

.. seealso::

	* :doc:`/modeling/parts_and_drawables`
	* :doc:`/rigging/deformers`
	* :doc:`/editors/properties/object_tab`
	* :doc:`/editors/history`
