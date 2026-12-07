*******
Rigging
*******

Rigging is the work of making a model move.  It adds parameters to control the model, deformers to move the art, and keyforms to store what each object looks like at the values of a parameter.  This chapter covers the tools for that doing work.  It also details the parts of a model's rig that Umamo keeps from an import on import, but does not have the tools to create yet.  See :doc:`/modelling/index` for preparing the art.

.. toctree::
	:maxdepth: 1

	deformers
	parameters
	keyforms
	posing_warps
	depth_rotation
	blend_shapes
	glue
	physics

The Rigging Workflow
====================

#. **Add the parameters** - The first artwork imported into a puppet adds the 39 standard parameters of the Humanoid template, unless :guilabel:`Parameter Template` is set to :guilabel:`None`.  Add others and set their names and ranges in the Parameters area.  See :doc:`/rigging/parameters`.
#. **Wrap the art in warps** - Select the drawables that move together and use :guilabel:`Create Warp Deformer`.  Warps can be nested, such as a small warp for an eye inside a larger one for the face.  Fit each lattice to its art in Edit Mode.  See :doc:`/rigging/deformers`.
#. **Pose, shape, and key** - Target a parameter, move it to the value to key, shape the lattice in Pose Mode, and press :kbd:`I`.  Repeat at the other values.  See :doc:`/rigging/posing_warps` and :doc:`/rigging/keyforms`.
#. **Key the other properties** - Opacity, colors, and draw order are keyed from the Properties area in the same way.  See :doc:`/rigging/keyforms`.
#. **Check the motion** - Move the parameters and review the keys in the Keyform Sheet.  Move or remove keys that are in the wrong place.  See :doc:`/areas/keyform_sheet`.
#. **Export** - Export the model as a CMO3 or a MOC3.  See :doc:`/files/exporting`.

Any step can be revisited later.  Regenerating the mesh of a drawable keeps its rig, so later changes to the art or the mesh do not undo this work.  See :doc:`/modelling/generate_mesh`.

.. figure:: /images/rigging/workflow.webp

	The Modelling workspace while rigging.

What You Can Author Today
=========================

Umamo can open and play a rig that was made in the Cubism Editor, and it can create most of what is listed here.  The rest is kept from an import but cannot be created yet.

.. list-table::
	:header-rows: 1

	* - Part of a rig
	  - Created in Umamo
	  - Kept from an import
	* - Parameters and their groups
	  - Yes.  They can be added, renamed, linked, grouped, reordered, and deleted.  Their ranges can be set, they can be made to repeat, and each can hold a note.
	  - Yes
	* - Warp deformers
	  - Yes.  They can be created, shaped, resized, moved, nested, duplicated, and deleted.
	  - Yes
	* - Rotation deformers
	  - No.  The base angle, opacity, colors, and flips can be edited.
	  - Yes
	* - Keys of a warp's lattice
	  - Yes, in Pose Mode.  The lattice can also be turned in depth and wrapped round a cylinder or a sphere.
	  - Yes
	* - Keys of opacity, colors, and draw order
	  - Yes
	  - Yes
	* - Keys of a drawable's mesh and a rotation's pivot
	  - No.  They can be moved and removed in the Keyform Sheet.
	  - Yes
	* - Blend shapes
	  - The parameter only.
	  - Yes
	* - Glue
	  - No.  Its intensity keys can be edited in the Keyform Sheet.
	  - Yes
	* - Physics, motions, and expressions
	  - No
	  - Kept and written back.

Something that is kept from an import stays in the puppet while it is open and is written back on export, unless the runtime target is older than the feature.  Everything except physics, motions, and expressions is also played in the viewport.  See :doc:`/files/runtime_targets` and :doc:`/files/cubism_interchange`.

.. seealso::

	* :doc:`/rigging/deformers`
	* :doc:`/rigging/parameters`
	* :doc:`/rigging/keyforms`
	* :doc:`/getting_started/coming_from_cubism`
