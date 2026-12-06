*****
Modes
*****

The mode sets what is edited and what the selection is made of.  Umamo has three modes: Object Mode, Edit Mode, and Pose Mode.  The mode is shared by every 2D Viewport and the UV Editor, so they all change together.

Object, Edit, and Pose Mode
===========================

.. list-table::
	:header-rows: 1

	* - Mode
	  - Edits
	  - Pose
	  - Keys
	* - :guilabel:`Object Mode`
	  - Whole objects: drawables and warp deformers
	  - Set by the parameters
	  - Can be keyed and edited
	* - :guilabel:`Edit Mode`
	  - The vertices of meshes or the lattice points of warp deformers
	  - Always the default pose
	  - Cannot be changed
	* - :guilabel:`Pose Mode`
	  - The lattice points of warp deformers
	  - Set by the parameters
	  - Can be keyed

The :guilabel:`Select Mode` buttons and their shortcuts :kbd:`1`, :kbd:`2`, and :kbd:`3` are only available in Edit Mode and Pose Mode.  See :doc:`/modelling/selecting`.

.. figure:: /images/modelling/mode_list.png

	The mode list in the header of the 2D Viewport.

Object Mode
-----------

Object Mode works on whole objects.  Clicking selects an object, dragging a box selects the objects inside it, and :kbd:`G`, :kbd:`R`, and :kbd:`S` move, rotate, and scale the selected objects.

The model is shown at the pose set by the parameters.  Objects can only be moved, rotated, or scaled while every parameter is at its default.  See :doc:`/modelling/transforming`.

Edit Mode
---------

Edit Mode works inside an object at the default pose.  It edits one of two things:

* **Meshes** - The vertices, edges, and faces of drawables can be selected, moved, merged, connected, and ripped.  Several drawables can be edited at once and each keeps its own selection.  See :doc:`/modelling/meshes`.
* **Lattices** - The lattice points of warp deformers are moved in the same way as vertices.  The keyed motion of the warp is resampled to follow the new shape.  See :doc:`/rigging/deformers`.

What is edited depends on the selection when Edit Mode is entered:

#. If the active object is a warp deformer, the lattices of the selected warp deformers are edited.
#. Otherwise the meshes of the selected drawables are edited.
#. If nothing selected has a mesh, the drawable that was edited last is selected and edited, or else the first drawable that can be.

The pose is locked in Edit Mode.  The viewport shows the model at its default pose and the Parameters editor shows every slider at its default and locks it.  The parameter values come back when leaving Edit Mode.  Keys can be selected in the Keyform Sheet, but cannot be changed.  See :doc:`/editors/parameters`.

Pose Mode
---------

Pose Mode shapes the lattices of warp deformers at the current pose so that the shape can be keyed.  The pose is not locked: set the pose with the parameters and then shape the lattice at that pose.

Lattice points are moved as they are in Edit Mode.  The new shape is an edit that is **not keyed** until it is stored with :guilabel:`Insert Keyframe` on :kbd:`I` or :guilabel:`Insert Key by Type` on :kbd:`K`.  See :doc:`/rigging/posing_warps`.

Pose Mode edits the selected warp deformers that are drawn at the current pose.  It can still be entered when there are none, to move the parameters and insert keys.

Switching Modes
===============

The mode can be changed with:

* The mode list at the left end of the 2D Viewport's header.
* :kbd:`Tab` and :kbd:`Ctrl-Tab`.  See `Toggle Edit Mode`_ and `Toggle Pose Mode`_.
* The :guilabel:`Object Mode`, :guilabel:`Edit Mode`, and :guilabel:`Pose Mode` commands in the command palette.

Changing the mode is an undo step.

The selection decides what the next mode edits, so select first.  Leaving Edit Mode keeps the element selection of each object that was edited and restores it the next time Edit Mode is entered.

A puppet file that was saved in Edit Mode or Pose Mode opens in that mode if it can still be entered.  Otherwise it opens in Object Mode.

Toggle Edit Mode
----------------

.. admonition:: Reference
	:class: refbox

	:Command palette: :guilabel:`Toggle Edit Mode`
	:Shortcut: :kbd:`Tab`

Enters Edit Mode from Object Mode or Pose Mode.  In Edit Mode it returns to the mode that Edit Mode was entered from.  If that was Pose Mode and the puppet no longer has deformers, it returns to Object Mode.

Toggle Pose Mode
----------------

.. admonition:: Reference
	:class: refbox

	:Command palette: :guilabel:`Toggle Pose Mode`
	:Shortcut: :kbd:`Ctrl-Tab`

Enters Pose Mode.  In Pose Mode it returns to the mode that Pose Mode was entered from.  On MacOS this shortcut uses the Control key and not :kbd:`Cmd`.

When a Mode Refuses to Open
===========================

A mode that cannot be entered leaves the current mode as it is.  In most cases a notice by the pointer says why.  See :doc:`/troubleshooting/common_messages`.

.. list-table::
	:header-rows: 1

	* - Mode
	  - Cause
	  - What to do
	* - Edit
	  - The active object is a rotation deformer.  ``Rotation deformers can't be edited yet.``
	  - Select a warp deformer or a drawable.
	* - Edit
	  - The warp deformer has no lattice.  ``This warp deformer has no lattice to edit.``
	  - There is nothing in it to edit.
	* - Edit
	  - A part or deformer above the warp deformer is hidden.  ``This warp deformer is not drawn at the default pose, so its lattice cannot be edited.``
	  - Show what is above it.  See :doc:`/editors/outliner`.
	* - Edit
	  - A part or deformer above every selected drawable is hidden.  ``Nothing to edit, every selected drawable is hidden by a parent.``
	  - Show the parent or select something else.
	* - Edit
	  - Nothing selected can be edited and the puppet has no drawable with a mesh.  No notice is shown.
	  - Generate a mesh for a drawable first.  See :doc:`/modelling/generate_mesh`.
	* - Pose
	  - The puppet has no deformers.  ``Pose mode needs a deformer to pose.``
	  - Create a warp deformer.  See :doc:`/rigging/deformers`.

.. seealso::

	* :doc:`/modelling/selecting`
	* :doc:`/modelling/transforming`
	* :doc:`/rigging/posing_warps`
	* :doc:`/editors/viewport_2d/index`
