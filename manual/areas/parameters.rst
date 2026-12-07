**********
Parameters
**********

The Parameters area has a control for every parameter of the rig.  Use it to pose the model with the sliders, to add and arrange the parameters, and to choose the parameter that the next key is made on.  A parameter that is linked with the one below it is shown as one 2D pad, and a parameter that repeats is shown as a dial.  What a parameter is, and what it does to the rig, is in :doc:`/rigging/parameters`.

.. figure:: /images/areas/parameters.png

	The Parameters area.

Row Types
=========

The list has four kinds of rows:

* **Group header** - A bar with an arrow and the name of a group.  Click it to show or hide the parameters in the group.
* **Slider** - A single parameter with its name, value, and track.
* **Dial** - A single parameter with its name, value, and a ring.  A repeating parameter has one by default.
* **2D pad** - Two linked parameters controlled together by a square.

Every row has a grip at its left edge for reordering.

Header
======

From left to right the header has the :guilabel:`Add Parameter` menu, the :guilabel:`New Group` button, the search field, the :guilabel:`Reset All` button, and the :guilabel:`Filters` button.  They only appear while a puppet is open.  If the header is too narrow, the controls that do not fit move into an overflow menu at its end.

Add Parameter
-------------

The :guilabel:`Add Parameter` menu creates a new parameter:

* :guilabel:`Add Keyform Parameter` - A parameter for keyforms.  Its slider has a round thumb.
* :guilabel:`Add Blend Shape Parameter` - A parameter that drives blend shapes.  Its slider has a square thumb.  Only available when the runtime target supports blend shape parameters, which is Cubism 4.2 and later.  See :doc:`/files/runtime_targets`.

The new parameter is named ``New Parameter``, ranges from -1 to 1 with a default of 0, and is added at the top of the list with its name ready to edit.

New Group
---------

Adds an empty group named ``New Group`` at the top of the list with its name ready to edit.  See `Groups`_.

Search
------

Type part of a name to list only the parameters that match.  The text is also matched against the ID of the parameter, so ``ParamAngleX`` finds the axis however it was renamed.  Search matching is case insensitive.

All groups are opened while searching, and groups without a match are hidden.  The search text is not saved with the puppet file.

Reset All
---------

The :guilabel:`Reset All` button returns every parameter to its default value as a single undo step.  It does nothing in Edit Mode.  See `Edit Mode Lock`_.

Filters
-------

The :guilabel:`Filters` button opens a list with one checkbox:

:guilabel:`Only parameters the selection uses`
	Lists only the parameters that move the selected objects.  For a drawable, these are the parameters of its own keyforms and of every deformer above it.  For a deformer, they are its own and those of its parents.  For a part, they are its draw order and those of the drawables inside it.  With nothing selected the filter lists everything.  It is off by default and it is saved into the puppet file.

The button's icon changes while the filter is on.

Sliders
=======

Click or drag anywhere on the track to set the value.  The model updates in every viewport as you drag.

Above the track are the parameter's name, the value field, and a link button if the parameter can be linked.  When the parameter value is not at the default a reset button will appear next to the value field that will reset the parameter to its default.

To rename the parameter, double-click its name or use :guilabel:`Rename` in the context menu.

A repeating parameter is drawn in a yellow accent color instead of purple.  Dragging past an end of its track carries the pointer round to the other end, so the drag goes on.  See `Repeat and Note`_.

.. figure:: /images/areas/parameters_sliders.png

	Sliders.

Range
-----

Click the name of a parameter, or the arrow before it, to show its :guilabel:`Min`, :guilabel:`Default`, and :guilabel:`Max` fields under the slider.  Click the name again to hide them.  Which range editors are open is saved with the puppet file.

When changing the values they will be coerced into valid ranges.  For example, if you attempt to set the maximum to below the minimum value it will change the minimum to be below the maximum and adjust the default.  A range cannot be made flat: When an edit makes the minimum and the maximum the same, the other end moves 1 away.  A flat parameter that comes from a file keeps its row, but it cannot be keyed.

.. figure:: /images/areas/parameters_range.png

	The range editor of a parameter.

Repeat and Note
---------------

Under the range fields are two more:

:guilabel:`Repeat`
	A checkbox.  A repeating parameter wraps: going past one end of its range comes back in at the other.  Each change is one undo step.  See :doc:`/rigging/parameters`.

:guilabel:`Note`
	A line of text of your own about the parameter.  The empty field reads ``Add a note``.  Spaces at the ends are trimmed, and a line break becomes a space.  Each edit is one undo step.

A pad shows them for each of its two parameters.

Value Field
-----------

Click the field to type a value, drag across it to scrub, or use the arrows at its ends.  A value outside the range is moved to the nearest end, or wraps round for a repeating parameter.  See :doc:`/areas/properties/index` for how number fields work.

A scrub over the field poses the model as you drag the same way that the slider does.  Dragging the width of the field covers the whole range, whatever its size.  Each click on an arrow changes the value by about a tenth of the range, rounded down to 1, 2, or 5 times a power of ten: 5 for a range of -30 to 30, and 0.1 for a range of 0 to 1.

Key Marks
---------

The track has a mark at every value where an object has a key:

* **Circle** - A keyform.
* **Square** - A blend shape key.

The marks come from every object in the model, not only the selection.  See :doc:`/areas/keyform_sheet` for the keys of a single object.

Snapping to Keys
----------------

Hold :kbd:`Ctrl` while you drag a slider, a dial, or a pad, and to make the control latch onto a key when it comes close to its mark.  Between marks it moves freely.  You can press or release :kbd:`Ctrl` in the middle of a drag.  On a repeating parameter the snap also reaches a key across the ends.

This is the Control key itself, on MacOS as well.

Dials
=====

A dial is a ring with a clock hand from its center to a thumb.  The ends of the range meet at a seam at the top and the value increases clockwise.

* Click on the ring to set the value to that angle.
* Drag round the ring to change the value.  On a repeating parameter the drag goes across the seam as often as you like.  On any other parameter it stops at the ends.

The ring has the same key marks as a track.

A repeating parameter is shown as a dial by default.  :guilabel:`Repeating Parameter Control` in Settings changes that for every repeating parameter, and the :guilabel:`Control` submenu of the context menu changes it for one.  See :doc:`/interface/settings` and `Control`_.

.. figure:: /images/areas/parameters_dial.png

	A slider and a dial.

The 2D Pad and Linking
======================

Two linked parameters are shown as one pad with a field for each parameter above a square.  Click or drag in the square to set both values at once.  The upper parameter is the horizontal axis and the lower parameter is the vertical axis, with its maximum at the top.

The square shows the keys of its two parameters: A line across it at each key of one axis, and a pip where the keys of both axes meet.  Hold :kbd:`Ctrl` while dragging to snap to them.  See `Snapping to Keys`_.

.. figure:: /images/areas/parameters_pad_keys.png

	The keys of both parameters on a 2D pad.

When either parameter of a pair repeats, the pair is shown as two dials side by side, the upper parameter on the left, each with its name.  The :guilabel:`Control` submenu chooses between the pad and the two dials.  See `Control`_.

Clicking either name opens a range editor with fields for both axes.

To link two sliders, click the link button on the first one.  The button is only shown when the parameter directly below it:

* Is in the same group.
* Is not already linked, and neither is the first one.
* Has a range to move in, as does the first one.

To unlink a pad, click the link button at the end of its upper axis.  Linking and unlinking only change how the pair is shown, not the pose.  When a targeted parameter is linked, both parameters of the new pad are targeted.

Choosing the Parameter to Key
=============================

New keys are made on the **targeted** parameter, which is drawn with a thick outline in the accent color.  The target is shared with the other areas, so the Keyform Sheet follows it.

To target a parameter, click its grip or an empty part of its island.  Clicking the grip of a pad targets both of its parameters.  Dragging a slider or editing its name or value does not change the target.

Pressing :kbd:`I` in the Properties area, the Keyform Sheet, or the viewport makes a key on the targeted parameter at its current value.  When linked parameters are selected, Umamo will ask which of the two parameters that the key should be inserted on.  See :doc:`/rigging/keyforms`.

Groups
======

A group collects parameters under a name.

* Click the header to open or close the group.  The open state is saved into the puppet file.
* Double-click the name to rename it.
* While searching, every group will be opened, but they will return to their saved state when clearing the search.

Groups cannot be put inside other groups.

To remove a group, right-click its header and choose :guilabel:`Delete Group`.  The parameters in the group are kept and take its place in the list.

Reordering
==========

Drag the grip at the left of a row to move it.  An indicator shows where the row will land.  Press :kbd:`Escape` while dragging to cancel.

* Drop on the top or bottom half of a row to place the dragged row before or after it.
* Drop a parameter on the middle of a group header to add it to the end of that group.
* A pad moves as a pair.
* A group can only be moved at the top level of the list.

The order is saved into the puppet file.

Context Menus
=============

Right-click a row or an empty place in the list to use a context menu.

.. list-table::
	:header-rows: 1

	* - Where
	  - Entries
	* - A slider or a dial
	  - :guilabel:`Rename`, :guilabel:`Toggle Repeat`, :guilabel:`Control`, :guilabel:`Delete Parameter`, :guilabel:`Add Keyform Parameter`, :guilabel:`Add Blend Shape Parameter`, :guilabel:`New Group`
	* - A pad or two dials
	  - The same.  :guilabel:`Rename`, :guilabel:`Toggle Repeat`, and :guilabel:`Delete Parameter` have a submenu to choose the axis.
	* - A group header
	  - :guilabel:`New Group`, :guilabel:`Rename`, :guilabel:`Delete Group`
	* - An empty place
	  - :guilabel:`Add Keyform Parameter`, :guilabel:`Add Blend Shape Parameter`, :guilabel:`New Group`

Toggle Repeat
-------------

.. admonition:: Reference
	:class: refbox

	:Menu: Context menu

Turns :guilabel:`Repeat` on or off for the parameter, the same as the checkbox in its range editor.  It is one undo step.

Control
-------

.. admonition:: Reference
	:class: refbox

	:Menu: Context menu

A submenu that chooses the control of one parameter or one pair.  The choice in use has a check mark.

.. list-table::
	:header-rows: 1

	* - Choice
	  - For
	  - Shows
	* - :guilabel:`Follow Settings`
	  - Both
	  - A dial for a repeating parameter if :guilabel:`Repeating Parameter Control` in Settings says so, and a slider or a pad otherwise.  This is the default.
	* - :guilabel:`Slider`
	  - A single parameter
	  - A slider, even when the parameter repeats.
	* - :guilabel:`Dial`
	  - A single parameter
	  - A dial, even when the parameter does not repeat.
	* - :guilabel:`Pad`
	  - A pair
	  - The 2D pad.
	* - :guilabel:`Two Dials`
	  - A pair
	  - A dial for each parameter.

The choice is not an undo step.  It is saved in the UMA file with the rest of the state of the area.

.. figure:: /images/areas/parameters_control_menu.png

	The Control submenu of a parameter.

Edit Mode Lock
==============

Edit Mode works on the puppet while it is at its rest pose, so the pose and parameters will be locked while it is active:

* Every slider, dial, and pad shows its default value and cannot be moved.
* :guilabel:`Reset All` does nothing.
* The pose from Object Mode comes back when you leave Edit Mode.

Changes to the puppet itself still work: Ranges, repeat, notes, links, names, adding, deleting, and reordering.  Pose Mode does not lock the sliders.  See :doc:`/modelling/modes`.

Deleting a Parameter
====================

:guilabel:`Delete Parameter` removes the parameter immediately without confirmation.  Use Undo to restore the deleted parameter.

Objects that were keyed on the parameter keep the keyform at its default value and lose the rest, so the rig keeps its neutral look.  If there was no key at the default, the nearest key is kept instead and those objects will look different at rest.  Umamo shows a notice with the number of affected objects when this happens.

.. seealso::

	* :doc:`/rigging/parameters`
	* :doc:`/areas/keyform_sheet`
	* :doc:`/interface/settings`
	* :doc:`/rigging/keyforms`
	* :doc:`/areas/history`
