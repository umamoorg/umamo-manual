*************
Keyform Sheet
*************

The Keyform Sheet shows the keys on the parameters that are targeted in the Parameters area.  Use it to see, select, move, add, and remove keys.  See :doc:`/rigging/keyforms` for what keys are and what they do in a rig.

.. figure:: /images/areas/keyform_sheet.png

	The Keyform Sheet.

Concept
=======

In comparison to a timeline has where it has a time interval across the top, the sheet has the value of one parameter.  The ruler runs from the minimum to the maximum of the parameter and a key stands at the value that it was made at.  The line on the ruler is the **playhead**, which is the value that the parameter has now.  When you move the slider in the Parameters area, the playhead follows.

The sheet shows a section for each **targeted** parameter.  Parameters are targeted in the Parameters area and with none targeted the sheet is empty.  A targeted 2D pad shows a section for each of its two parameters.  Click the heading of a section to fold it.  See :doc:`/areas/parameters`.

Each section covers the full range of its parameter and all sections share one zoom.

Reading the Sheet
=================

Owner Rows
----------

Tracks are grouped under **owner rows**, one for each part, deformer, drawable, or glue that has keys on the parameter.  The row shows the icon, name, and type of the item.  A glue is named for the two drawables it joins, such as ``Hair Front ↔ Hair Back``.

Click the arrow of an owner row to open or close it.

Track Kinds
-----------

:guilabel:`Geometry`
	The shape of the item: The mesh of a drawable, the lattice of a warp deformer, or the transform of a rotation deformer.  The marks are round.

Property tracks
	One for each keyed property: :guilabel:`Draw Order`, :guilabel:`Opacity`, :guilabel:`Multiply`, :guilabel:`Screen`, :guilabel:`Flip X`, :guilabel:`Flip Y`, or :guilabel:`Glue Intensity`.  The marks are round.

:guilabel:`Blend Shape`
	A blend shape that the parameter drives.  The marks are square.  They are read-only and cannot be selected, moved, or removed here.

Summary Marks
-------------

A closed owner row shows **summary marks**, one for each value where any of its tracks has a key.  A summary mark acts on all of the keys under it:

* Click it to select them.
* Drag it to move them.
* Right-click it and choose :guilabel:`Delete Key` to remove them.
* Drag a box over it to select them.  See `Selecting Keys`_.

A summary mark is drawn half filled when only some of the keys under it are selected.

Blend shape keys are not included in summary marks.

Pending Circle
--------------

An orange ring at the playhead of a track means the item has an **edit that is not keyed**, such as a value typed into a keyed field in the Properties area or a lattice shaped in Pose Mode.  The edit is lost when the parameter is moved.  Press :kbd:`I` over the track to turn the edit into a key.

An owner row with a pending edit is opened automatically.  See :doc:`/areas/properties/index` for the fields that can hold an edit.

Header Filters
==============

The :guilabel:`Filters` button in the header has a checkbox for each kind of track:

* :guilabel:`Deformation Tracks` - The :guilabel:`Geometry` tracks.
* :guilabel:`Property Tracks` - The opacity, color, draw order, flip, and glue tracks.
* :guilabel:`Blend Shape Tracks` - The blend shapes.

All three are on by default.  An owner with no tracks left is hidden.  The filters are saved into the puppet file.

Selecting Keys
==============

The key selection is shared by every Keyform Sheet and is part of the undo history.

* **Click** a mark to select it.  The parameter is also moved to the key.
* :kbd:`Shift`-click a mark to add it to or remove it from the selection without moving the parameter.
* **Click** or **drag** on an empty part of a track to move the parameter to that value.  This clears the selection unless :kbd:`Shift` is held.  Hold :kbd:`Ctrl` while dragging to snap the parameter to the shown keys.
* Press :kbd:`B` and drag a box to select every mark inside it.  :kbd:`Shift` adds to the selection.

Selected marks are drawn in the accent color.

Inserting and Removing Keys
===========================

Keys are inserted and removed at the pointer.  Over a track, the key is on the parameter of that section.  Over a property in the Properties area, the key is on the targeted parameter.  See :doc:`/areas/parameters`.

Insert Key
----------

.. admonition:: Reference
	:class: refbox

	:Mode: Object Mode, Pose Mode
	:Menu: Context menu
	:Shortcut: :kbd:`I`

Over a track of the sheet, makes a key at the spot you point at.  The new key keeps the shape of the track as it was, so inserting does not change anything on its own.  Then you move the parameter to the new key and edit.

Over a property in the Properties area, or when the pointer is over nothing in particular, makes a key at the pose.  If you edited the property and have not keyed it, the edit is what the key stores.  If you have not edited it, the key stores what the property is now, which pins what is on the screen before you go on to edit.  In Pose Mode, over a 2D Viewport, it keys the lattices of the posed warps.  See :doc:`/rigging/posing_warps`.

If the pointer is over nothing that can be keyed, a notice says ``Point at a keyable property to insert a key.``  Insert is one undo step.

Delete Key
----------

.. admonition:: Reference
	:class: refbox

	:Mode: Object Mode, Pose Mode
	:Menu: Context menu
	:Shortcut: :kbd:`Alt-I`

Removes the key under the pointer.  Pointing at a Keyform Sheet track, but not at a key removes nothing.  Over a Properties field it removes the key at the pose.

:guilabel:`Delete Selected Keys` removes every selected key.  It is bound to :kbd:`Delete` in the Default keymap and is in the command palette.

Insert Key by Type
------------------

.. admonition:: Reference
	:class: refbox

	:Mode: Pose Mode
	:Menu: Context menu
	:Shortcut: :kbd:`K`

Opens the Insert Key pie over a 2D Viewport to choose what to key on the posed warp deformers: the lattice, the opacity, the colors, or all of them.  The choices are also available as the commands :guilabel:`Insert Lattice Key`, :guilabel:`Insert Opacity Key`, :guilabel:`Insert Color Keys`, and :guilabel:`Insert All Keys`.  :guilabel:`Clear Pose Edits` discards the edits that have not been keyed.  See :doc:`/interface/pie_menus` and :doc:`/rigging/posing_warps`.

Moving Keys
===========

Drag a mark left or right to move its key to a new value.

* Dragging a selected mark moves the whole selection.
* Dragging a mark that is not selected selects it first.
* Keys stop at the ends of the range.
* A key can be moved past its neighbors.
* Hold :kbd:`Ctrl` while dragging to snap the keys to the keys of the other rows and to the playhead.  This is the Control key itself, on MacOS as well.
* :kbd:`Left` and :kbd:`Right` nudge the selected keys by one hundredth of the range.  The commands are :guilabel:`Nudge Key Left` and :guilabel:`Nudge Key Right`.

Window Controls
===============

The sheet shows the whole range by default.

* **Wheel** - Scrolls the list of tracks.
* :kbd:`Ctrl`-wheel - Zooms around the pointer.
* :kbd:`Shift`-wheel or middle button drag - Pans.
* **Scrollbar** - The bar under the sheet shows which part of the range is visible.  Drag it to pan.  It is hidden while the whole range is visible.
* :kbd:`Home` - :guilabel:`Frame All Keys` shows the whole range again.

Drag the separator between the names and the tracks to change the width of the names.

Context Menus
=============

.. list-table::
	:header-rows: 1

	* - Where
	  - Entry
	* - A mark
	  - :guilabel:`Delete Key`
	* - An empty part of a track
	  - :guilabel:`Insert Key` at the value that was clicked
	* - A summary mark
	  - :guilabel:`Delete Key` for every key under it
	* - The name of an owner
	  - :guilabel:`Select Drawable`, :guilabel:`Select Part`, :guilabel:`Select Warp Deformer`, or :guilabel:`Select Rotation Deformer`.  This selects the item itself, not its keys.

Glue owners and blend shape tracks have no context menu.

Edit Mode Restriction
=====================

Keys cannot be changed in Edit Mode.  Marks can still be selected, but they cannot be moved, inserted, or deleted.  Switch to Object Mode or Pose Mode to edit keys.  See :doc:`/modelling/modes`.

.. seealso::

	* :doc:`/rigging/keyforms`
	* :doc:`/rigging/posing_warps`
	* :doc:`/areas/parameters`
	* :doc:`/areas/properties/index`
