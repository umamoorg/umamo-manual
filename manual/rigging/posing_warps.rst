*****************************
Pose Mode and Keying Lattices
*****************************

Pose Mode is where a warp deformer is given its motion.  Set the parameters to a pose, shape the lattice of the warp so that the art looks right at that pose, and key it.  Umamo then blends between that key and the others as the parameter moves.  See :doc:`/modelling/modes` for the mode itself and :doc:`/rigging/keyforms` for the keys.

Entering Pose Mode
==================

Press :kbd:`Ctrl-Tab` over the 2D Viewport or choose :guilabel:`Pose Mode` in the mode list of its header.  On MacOS this shortcut uses the Control key and not :kbd:`Cmd`.

Pose Mode edits the selected warp deformers that are drawn at the current pose.  With none selected, the warp that was posed last is selected and edited or else the first warp that is drawn.  Pose Mode cannot be entered if the puppet has no deformers.

Unlike Edit Mode, Pose Mode does not lock the pose.  The sliders in the Parameters area work, the viewport shows the model at the current pose, and the lattice is shown as posed and not at rest.  Only the warps that Pose Mode was entered with can be shaped.  The others are only drawn if the :guilabel:`Deformers` overlay is on.

To pose another warp without leaving the mode, press :kbd:`Alt-Q` with the pointer over it.  If several lattices are under the pointer, a list will open to choose from.  :kbd:`Tab` switches to Edit Mode on the same warp at rest, and :kbd:`Tab` again returns to Pose Mode.  :kbd:`Ctrl-Tab` leaves Pose Mode.

Posing a Lattice
================

The lattice is selected and edited as it is in Edit Mode.  The select modes :kbd:`1`, :kbd:`2`, and :kbd:`3` select points, grid lines, or cells.  Clicking, box select, circle select, :guilabel:`Select All`, :guilabel:`Invert Selection`, and :guilabel:`Select Linked` all work.  A click on empty canvas clears the selected points, but not the selected objects.

:kbd:`G`, :kbd:`R`, and :kbd:`S` move, rotate, and scale the selected points, and :kbd:`Shift-V` slides a point along its grid line.  The pivots, proportional editing, snapping, and the position fields of the sidebar also work.  To move the whole lattice at the pose, select every point and press :kbd:`G`.  See :doc:`/modelling/transforming`, :doc:`/modelling/proportional_editing`, and :doc:`/modelling/snapping`.

In Pose Mode a rotate can also turn the lattice in depth, about the X or the Z axis, and To Shape can wrap it round a cylinder or a sphere.  See :doc:`/rigging/depth_rotation`.

Pose Mode differs from Edit Mode in two ways:

* **The art follows** - The art moves with the lattice as it is shaped, which shows what the warp does to the art at this pose.  The art of the warps nested inside the warp follows as well.
* **The shape is for this pose** - The shape is stored for the current values of the parameters and not for the rest pose.

Each confirmed edit is one undo step, and its values can then be changed in the operation strip.  See :doc:`/interface/operation_strip`.

Pending (Unkeyed) Edits
=======================

A shape is **pending** until it is keyed.  It is shown, but is not stored in the warp.  A pending shape is marked in orange in three places:

* The lines of the lattice in the viewport.
* A ring at the playhead on the :guilabel:`Geometry` track of the warp in the Keyform Sheet.  The row of the warp is added if the warp was not keyed on the targeted parameter.
* The :guilabel:`Lattice` row in the Data tab of the Properties area.

A pending shape is also shown in Object Mode.  It is not shown in Edit Mode, which always shows the rest pose, and it comes back on returning to Pose Mode.  A pending shape does not mark the puppet file as having unsaved changes.

A pending shape is discarded when:

* **The pose changes** - A slider is moved, a value is typed, or a key mark is clicked in the Keyform Sheet.  Undo brings back both the pose and the shape.
* **The warp is changed in another way** - It is moved in Object Mode, reshaped in Edit Mode, resized, keyed, reparented, or deleted.

A pending shape is not saved.  An UMA file that is saved with one reopens in Pose Mode on the same warps without it, so key the shape first.

.. figure:: /images/rigging/pose_pending.webp

	A shape that has been made and not keyed.

Keying the Pose
===============

Target the parameter that the key should be on and then key the shape:

* :kbd:`I` over the 2D Viewport - Keys the lattice of every posed warp, along with any pending opacity or color edits of those warps.  A key is added to the :guilabel:`Geometry` track at the playhead and the orange marking is cleared.
* :kbd:`K` over the 2D Viewport - Opens the Insert Key pie to key the lattice, the opacity, the colors, or all of them.  See :doc:`/rigging/keyforms`.
* :kbd:`I` over the :guilabel:`Lattice` row of the Properties area or the :guilabel:`Geometry` track of the warp in the Keyform Sheet - Keys the shape at the playhead, wherever the pointer is on the track.
* :kbd:`Alt-I` over the 2D Viewport - Removes the key at the pose, along with the keys of any values that are still pending on the posed warps.  The last axis of a warp is never removed, so removing a key that would remove it is refused.

A warp that was not keyed on the targeted parameter gets three keys at the minimum, default, and maximum of the parameter that store its previous shape, so nothing changes at the other values and the key at the pose stores the new shape.  A warp that is keyed on several parameters stores the shape in the one cell at the pose.

A notice is shown if no parameter is targeted.  If a linked pad is targeted, Umamo asks which parameter to key.  When several warps are posed, all of them are keyed in one step.

A key stores the shape as shown minus the blend shapes that the warp has at the pose, so a blend shape is not keyed into the lattice.  See :doc:`/rigging/blend_shapes`.

Clearing Pose Edits
===================

.. admonition:: Reference
	:class: refbox

	:Mode: Pose Mode
	:Menu: Context menu

:guilabel:`Clear Pose Edits` discards every pending edit, including the shapes of lattices and any typed opacity or color values, as one undo step.  It is also in the command palette and has no default shortcut.  It is greyed out when there are no pending edits.

Moving Parameters While Posing
==============================

The parameters can be moved in Pose Mode because choosing the pose is part of the work.  Set the pose, shape the lattice, and key it before moving on to the next pose.  Moving a parameter after shaping and before keying discards the shape.

To check a key, move the slider away and back, or click its mark in the Keyform Sheet, which puts the parameter exactly on the key.  On a key the shape is the keyed shape and between two keys it is a blend of them.

Rotation Deformers Are Not Poseable
===================================

Pose Mode only shapes the lattices of warp deformers.  A rotation deformer is not edited even when it is selected.  Its opacity, colors, and flips can still be keyed from the Properties area in Object Mode or Pose Mode.  See :doc:`/rigging/deformers`.

.. seealso::

	* :doc:`/modelling/modes`
	* :doc:`/rigging/keyforms`
	* :doc:`/rigging/depth_rotation`
	* :doc:`/rigging/deformers`
	* :doc:`/areas/keyform_sheet`
