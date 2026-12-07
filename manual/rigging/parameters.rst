**********
Parameters
**********

A parameter is a control that moves the model, such as Angle X to rotate the head or Eye Open to close an eyelid.  A parameter is a number with a range and does nothing by itself.  The objects of the model are **keyed** on it, which sets what each of them looks like at certain values.  See :doc:`/areas/parameters` for the area that shows them.

What a Parameter Is
===================

A parameter has:

* **Name** - The label in the Parameters area.  It can be changed freely.
* **ID** - What a Cubism runtime or a face tracker uses to find the parameter, such as ``ParamAngleX``.  It is set when the parameter is created or imported.  Renaming does not change it and it cannot be edited in Umamo.
* **Range** - A minimum, a maximum, and a default, which is the value at rest.
* **Kind** - Keyform or blend shape.  See `Parameter Kinds`_.
* **Repeat** - Whether the value wraps round at the ends of the range.  See `Repeating Parameters`_.
* **Note** - A line of text of your own about the parameter.  See `Notes`_.

The **pose** of the model is the value of every parameter.  The model is at its rest pose when every parameter is at its default.  This is the pose that Edit Mode shows and that transforms in Object Mode need.  The pose is changed in the Parameters area or by clicking a key in the Keyform Sheet.  The values that are not at their default are saved into the UMA file.

Parameters come from an import, from the parameter template, or from :guilabel:`Add Parameter` in the Parameters area.  A new parameter is named ``New Parameter``, ranges from -1 to 1 with a default of 0, and has the ID ``Param``, ``Param2``, ``Param3``, and so on.

Parameter Kinds
===============

The kind of a parameter is chosen when it is created and cannot be changed afterwards.

Keyform Parameters
------------------

The usual kind.  Objects that are keyed on it have a shape at each key and between two keys the object is blended between their shapes.  For example, a head that is keyed on Angle X at -30, 0, and 30 shows the left, the front, and the right.  Its slider has a round thumb and its keys are circles.  See :doc:`/rigging/keyforms`.

Blend Shape Parameters
----------------------

Drives shapes that are added to an object.  A keyform sets what the object looks like at a value.  A blend shape adds an amount of a change at a value, and several blend shapes on one object add together.  Its slider has a square thumb and its keys are squares.  Blend shape parameters are a Cubism 4.2 feature, so :guilabel:`Add Blend Shape Parameter` is only available when the runtime target supports them.  See :doc:`/rigging/blend_shapes` and :doc:`/files/runtime_targets`.

Keyform and Blend Shape Difference
----------------------------------

The two kinds store different things.  A keyform stores what a property is at its key, such as the position of each vertex or lattice point, an opacity, or a draw order.  A blend shape key stores how far the property is from its rest shape and that change is added to what the keyforms give at the current pose.  A keyform parameter selects between shapes and a blend shape parameter adds to them.  You can think of a keyform as an absolute stored value and a blend shape that relatively adds on to stored values.

A blend shape can also add to opacity, draw order, and colors, and to the pivot of a rotation deformer, depending on the object and the runtime target.  See :doc:`/rigging/blend_shapes`.

* **Keyform** - A vertex of the mouth is at x = 100 at Angle X 0 and at x = 140 at Angle X 30.  At Angle X 15 it is at x = 120.  Each key holds the position itself.
* **Blend shape** - A Smile blend shape moves the vertex 4 pixels up at its key 1.  At 0.5 the vertex moves 2 pixels, and at 0 it does not move.  The key holds the 4 pixels of change.
* **Together** - At Angle X 15 and Smile 0.5, the keyforms put the vertex at x = 120 and the blend shape moves it 2 pixels up from there.  The same blend shape works at every head angle.
* **Keys needed** - With keyforms only, a smile at every head angle needs the mouth keyed on Angle X at -30, 0, and 30 and on Smile at 0 and 1, which is 3 × 2 = 6 shapes.  As a blend shape it is the 3 shapes of the head turn and 1 shape for the smile.
* **Sum** - Blend shapes on one object are added.  Two blend shapes that each move the vertex 3 pixels up, both at their key, move it 6 pixels.  Opacity and colors are limited to 0 to 1 after the sum, so a blend shape that adds 0.5 to an opacity of 0.8 gives 1.

Range
=====

The range is set with the :guilabel:`Min`, :guilabel:`Default`, and :guilabel:`Max` fields of the parameter.  The values are adjusted after each change so that the minimum is below the maximum and the default is inside the range.  See :doc:`/areas/parameters`.

The range is how far the slider can move and the span that keys are made over.  It can be changed in any mode.  Changing it does not move any keys, and a key that ends up outside the new range cannot be reached with the slider.

The default is the rest pose.  Edit Mode shows the model there, and a warp that is not drawn at the default pose cannot be edited in Edit Mode, so keep the default within the keyed values.

Groups
======

A group is a named folder for parameters in the Parameters area.  Groups only organize the list and have no effect on how the model moves.  Create one with :guilabel:`New Group`, drag parameters into it, and rename it.  Groups are saved in an UMA file, in a CMO3, and in the ``.cdi3.json`` file next to a MOC3.  A MOC3 that is imported without that file has no groups.  See :doc:`/files/cubism_interchange`.

Linked Pairs
============

Two parameters can be **linked**, which Cubism calls combined parameters.  A linked pair is shown as one 2D pad with a single handle that moves both, such as Angle X and Angle Y for the head.  Each remains an ordinary parameter with its own range and keys.  Linking only changes how the two are shown, so linking and unlinking do not change the pose.

A parameter is linked with the one directly below it in the same group and neither can be in another link.  Links are saved in an UMA file, in a CMO3, and in the ``.cdi3.json`` file of a MOC3.

When a key is inserted while a linked pad is targeted, Umamo asks which of the two parameters the key is for.  See :doc:`/areas/parameters`.

Parameter Templates
===================

:guilabel:`Parameter Template` in the :guilabel:`Import` category of the Settings window sets which parameters a puppet without any gets when its first artwork is imported.

:guilabel:`Humanoid`
	The default.  The 39 standard parameters that Live2D publishes, with the IDs, ranges, and defaults that Live2D-compatible runtimes and face trackers expect.

:guilabel:`None`
	No parameters.

A puppet that already has parameters keeps them regardless of the template.  The names are in English and can be changed, but the IDs cannot.  The Humanoid template has these parameters:

.. list-table::
	:header-rows: 1

	* - IDs
	  - Range
	  - Default
	* - ``ParamAngleX``, ``ParamAngleY``, ``ParamAngleZ``
	  - -30 to 30
	  - 0
	* - ``ParamBaseX``, ``ParamBaseY``
	  - -30 to 30
	  - 0
	* - ``ParamEyeLOpen``, ``ParamEyeROpen``
	  - 0 to 1
	  - 1
	* - ``ParamEyeLSmile``, ``ParamEyeRSmile``
	  - 0 to 1
	  - 0
	* - ``ParamEyeBallX``, ``ParamEyeBallY``
	  - -1 to 1
	  - 0
	* - ``ParamBrowLY``, ``ParamBrowRY``, ``ParamBrowLX``, ``ParamBrowRX``, ``ParamBrowLAngle``, ``ParamBrowRAngle``, ``ParamBrowLForm``, ``ParamBrowRForm``
	  - -1 to 1
	  - 0
	* - ``ParamMouthForm``
	  - -1 to 1
	  - 0
	* - ``ParamMouthOpenY``, ``ParamCheek``, ``ParamBreath``, ``ParamHairFluffy``
	  - 0 to 1
	  - 0
	* - ``ParamBodyAngleX``, ``ParamBodyAngleY``, ``ParamBodyAngleZ``
	  - -10 to 10
	  - 0
	* - ``ParamArmLA``, ``ParamArmRA``, ``ParamArmLB``, ``ParamArmRB``, ``ParamHandL``, ``ParamHandR``, ``ParamShoulderY``
	  - -10 to 10
	  - 0
	* - ``ParamHairFront``, ``ParamHairSide``, ``ParamHairBack``, ``ParamBustX``, ``ParamBustY``
	  - -1 to 1
	  - 0

A template cannot be applied to a puppet that already has parameters.  See :doc:`/artwork/importing`.

Deleting a Parameter
====================

:guilabel:`Delete Parameter` removes the parameter and everything that was keyed on it.  Each object that was keyed on the parameter keeps the shape that it had at the default of the parameter, so the model keeps its neutral look and only loses the motion of that parameter.  If there was no key at the default, the nearest key is kept instead, so some objects look different at rest, and a notice shows how many.  The blend shapes and weight limits that used the parameter are also removed.  Undo restores all of it.

Files outside the puppet can still refer to the parameter.  The physics settings of a CMO3 and the expression and motion files of a MOC3 are not edited by Umamo and are written unchanged, so the export report lists the ones that refer to a missing parameter.  See :doc:`/files/export_notices`.

Repeating Parameters
====================

A parameter can be set to **repeat**, so that a value past one end of its range comes back in at the other.  It is meant for motion that goes round, such as a wheel or a tail.

Turn it on with the :guilabel:`Repeat` checkbox in the range editor of the parameter or with :guilabel:`Toggle Repeat` in its context menu.  The Parameters area then shows the parameter as a dial in an accent color of its own and a drag past one end of the control goes on from the other.  See :doc:`/areas/parameters`.

The value wraps into the range, so the maximum is the same value as the minimum.  For a loop without a jump, give the keys at the two ends the same shape.

Repeat is saved in an UMA file, in a CMO3, and in a MOC3 for any runtime target.

Notes
=====

Each parameter can hold a **note**, a line of text for whoever works on the rig, such as what the parameter is for.  Type it in the :guilabel:`Note` field of the range editor.  See :doc:`/areas/parameters`.

A note is saved in an UMA file and in a CMO3, where it is the description of the parameter.  In the Cubism Editor it is referred to the parameter description.  A MOC3 does not store notes.

Current Limitations
===================

* The ID of a parameter cannot be changed, so a new parameter always has an ID such as ``Param`` or ``Param2``.  A runtime that looks for a standard ID needs the :guilabel:`Humanoid` template or an imported model.
* The kind of a parameter cannot be changed after it is created.
* A template is only applied when artwork is imported into a puppet without parameters.
* Parameters cannot be duplicated.

.. seealso::

	* :doc:`/areas/parameters`
	* :doc:`/rigging/keyforms`
	* :doc:`/rigging/blend_shapes`
	* :doc:`/artwork/importing`
	* :doc:`/files/runtime_targets`
