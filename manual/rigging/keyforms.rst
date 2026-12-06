********
Keyforms
********

A **keyform** stores what an object, or one of its properties, looks like at a particular value of a parameter.  Keyforms are stored at the values that matter and Umamo blends between them.  For example, a head with keyforms at Angle X of -30, 0, and 30 turns smoothly through every value in between.  See :doc:`/editors/parameters` for the sliders and :doc:`/editors/keyform_sheet` for viewing and rearranging the keys.

Keyform Grids
=============

Every object that is keyed has a **keyform grid**.  The grid has an **axis** for each parameter that the object is keyed on, with the values of the keys along it, and a keyform in every **cell**, one for each combination of keys.  An object keyed on Angle X at three values has three cells.  If it is also keyed on Angle Y at three values, it has nine.  Each additional parameter multiplies the number of cells, so an object that is keyed on many parameters grows quickly.

At a pose, the value on each axis selects the cells around it, and their keyforms are blended linearly: Between two keys on one axis, between the four nearest on two axes, and so on.  A value that cannot be blended, such as the flip of a rotation deformer, takes the value of the key below the pose.

What can be keyed on each kind of object:

.. list-table::
	:header-rows: 1

	* - Object
	  - Keyable
	* - Warp deformer
	  - The shape of its lattice.  Its opacity, multiply color, and screen color.
	* - Rotation deformer
	  - The origin, angle, and scale of its pivot.  Its opacity and colors.  The two flips.
	* - Drawable
	  - The shape of its mesh.  Its draw order, opacity, multiply color, and screen color.
	* - Part
	  - Its draw order.  The opacity and colors of an isolated part.
	* - Glue
	  - Its intensity.  See :doc:`/rigging/glue`.

A property without a track has a single **static** value, which is what editing its field changes.  It gets a track the first time that it is keyed.

The keyform at the default of every parameter is the rest shape of the object, which is what Edit Mode shows and edits.  See :doc:`/modelling/modes`.

.. figure:: /images/rigging/keyforms.webp

	Warp deformer with its key information in the Parameters, Keyform Sheet, and Properties areas.

Insert and Delete Keyframes
===========================

To insert a key, set the pose, edit the object at that pose, and then key it:

#. **Target the parameter** - Click its grip or an empty part of its island in the Parameters editor.  The key is inserted on the targeted parameter.  If two are targeted, as with a linked pad, Umamo asks which one.  A notice is shown if none is targeted.
#. **Move the parameter** - Set it to the value for the key.
#. **Edit** - For a property, type a value into its field in the Properties editor.  For the lattice of a warp, shape it in Pose Mode.  The edit is **pending** until it is keyed.  It is shown, but it is lost when the parameter is moved.
#. **Key** - Press :kbd:`I` with the pointer over the field, the track, or the viewport.

The first key of a property on a parameter also adds keys at the minimum, default, and maximum of the parameter that store the current value, so nothing changes at the other values.  If the pose is between two existing keys, a key that keeps the current blend is inserted there first and then takes the edit, so inserting a key does not change the blend around it.  A lattice that is keyed on other parameters as well gets a key on each of them where the pose is not on a key, and the new shape is stored in the one cell at the pose.

Insert Keyframe
---------------

.. admonition:: Reference
	:class: refbox

	:Mode: Object Mode, Pose Mode
	:Menu: Context menu
	:Shortcut: :kbd:`I`

Keys what is under the pointer:

* **Field in the Properties editor** - Keys the field at the pose.  If the field has a pending edit, the edit is what the key stores.  Otherwise the key stores the current value of the field.
* **Track in the Keyform Sheet** - Inserts a key at the value under the pointer that keeps the shape of the track.  If the object has a pending edit, the edit is keyed at the pose instead, wherever the pointer is on the track.
* **2D Viewport in Pose Mode** - Keys the lattice of every posed warp, along with any pending opacity or color edits of those warps.  See :doc:`/rigging/posing_warps`.

A notice is shown if nothing under the pointer can be keyed.

Delete Keyframe
---------------

.. admonition:: Reference
	:class: refbox

	:Mode: Object Mode, Pose Mode
	:Menu: Context menu
	:Shortcut: :kbd:`Alt-I`

Removes a key from the same three places as :guilabel:`Insert Keyframe`:

* **Field in the Properties editor** - Removes the key at the pose.
* **Track in the Keyform Sheet** - Removes the key under the pointer.
* **2D Viewport in Pose Mode** - Removes the key at the pose from every posed warp.

If the pose is between keys, or the pointer is on a track but not on a key, nothing is removed.  Umamo does not guess which neighbor was meant.  If two parameters are targeted, as with a linked pad, Umamo asks which one to remove the key from.

What happens next depends on how many keys the axis has:

* **Three or more keys** - The key is removed, along with the keyforms stored at it.
* **Two keys** - An axis with one key cannot blend, so the axis is removed instead.  The keyform of the remaining key applies at every value of the parameter.
* **The only axis of a property** - The track is removed and the property returns to its single static value.  The mesh of a drawable returns to its rest shape.
* **The only axis of a deformer** - The removal is refused.  The shape of a deformer is stored only in its keyforms, so without them the deformer and everything under it would disappear.

Insert Key by Type
==================

.. admonition:: Reference
	:class: refbox

	:Mode: Pose Mode
	:Menu: Context menu
	:Shortcut: :kbd:`K`

A warp has several properties that can be keyed.  :kbd:`I` keys the lattice and any pending edits.  :kbd:`K` over a 2D Viewport opens the Insert Key pie to choose what to key:

* :guilabel:`Lattice` - The shape of every posed warp.
* :guilabel:`Opacity` - The opacity of every posed warp.
* :guilabel:`Colors` - The multiply and screen colors together.  Greyed out when the runtime target is older than Cubism 4.2, which has no colors.
* :guilabel:`All` - All of them in one step.

The same choices are available as the commands :guilabel:`Insert Lattice Key`, :guilabel:`Insert Opacity Key`, :guilabel:`Insert Color Keys`, and :guilabel:`Insert All Keys`.  When a linked pad is targeted, Umamo asks which parameter to key after the choice is made.  See :doc:`/interface/pie_menus`.

Editing Keys on the Sheet
=========================

Keys are viewed and rearranged in the Keyform Sheet.  Drag a mark to move its key along the parameter, or nudge it with :kbd:`Left` and :kbd:`Right`.  Use :guilabel:`Delete Keyframe` to remove a key and :guilabel:`Insert Keyframe` to add one at a value.  Moving a key changes the value at which its keyform applies but not the keyform.  A key can be moved past its neighbors.  Keys cannot be inserted, removed, or moved in Edit Mode.  See :doc:`/editors/keyform_sheet`.

Current Limitations
===================

* Only the lattice of a warp can be shaped at a pose.  The mesh of a drawable and the pivot of a rotation deformer cannot be keyed by hand.  The keys that they have from an imported model can be moved, removed, and inserted in the Keyform Sheet, and an inserted key keeps the existing shape.
* There is no automatic keying.  An edit to a keyed field is pending until :kbd:`I` is pressed.
* The keys of a blend shape are shown as squares and cannot be selected or moved.  See :doc:`/rigging/blend_shapes`.
* The intensity of a glue can be keyed in the Keyform Sheet, but has no field in the Properties editor.  See :doc:`/rigging/glue`.
* Blending between keys is always linear.

.. seealso::

	* :doc:`/rigging/posing_warps`
	* :doc:`/editors/keyform_sheet`
	* :doc:`/editors/properties/index`
	* :doc:`/rigging/parameters`
	* :doc:`/rigging/blend_shapes`
