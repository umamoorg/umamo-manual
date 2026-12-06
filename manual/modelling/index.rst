*********
Modelling
*********

Modelling is the work between importing artwork and rigging it: arranging the parts and drawables, setting how they are stacked, blended, and masked, and building the meshes that the deformers and armature(rig) deforms.  This chapter covers the tools for that work.  See :doc:`/rigging/index` for making the model move.

.. toctree::
	:maxdepth: 1

	parts_and_drawables
	modes
	selecting
	transforming
	snapping
	proportional_editing
	meshes
	generate_mesh
	blending_and_masking

Parts, Drawables, and Deformers
===============================

A model is made of three kinds of objects:

:doc:`Drawables </modelling/parts_and_drawables>`
	The pieces of art.  A drawable has a mesh that its art is drawn on and settings for how it is stacked, blended, and masked.  Importing artwork creates one for each layer.

:doc:`Parts </modelling/parts_and_drawables>`
	Groups of drawables and other parts.  A part stacks, shows, and hides its contents together and can draw them as one layer.

:doc:`Deformers </rigging/deformers>`
	Move the drawables.  A warp deformer bends its contents with a lattice and a rotation deformer rotates them around a pivot.  Deformers are part of rigging, but the meshes that they bend are made here.

Parts and drawables are arranged in a tree that sets the stacking order.  Deformers are arranged in a second tree that sets how things move.  Every drawable is in both.  See :doc:`/modelling/parts_and_drawables`.

Where Modelling Happens
=======================

Most modelling is done in the default Modelling workspace, which is the workspace that Umamo opens with.  See :doc:`/interface/workspaces`.

:doc:`2D Viewport </editors/viewport_2d/index>`
	Where the model is selected, moved, and shaped.  The mode sets what is edited: whole objects in Object Mode, meshes and lattices in Edit Mode, and lattices at a pose in Pose Mode.  See :doc:`/modelling/modes`.

:doc:`Outliner </editors/outliner>`
	Lists the parts, drawables, and deformers as a tree.  Objects are selected, renamed, hidden, deleted, and reparented here.

:doc:`Properties </editors/properties/index>`
	Has the settings of the selected object, such as its draw order, blend mode, and masks, and its exact position and size.

:doc:`UV Editor </editors/uv_editor/index>`
	Where the texture coordinates of a mesh are edited and art is placed on the atlas.  It shares the selection, select mode, and snapping with the viewport.

A typical order of work:

#. **Import the artwork** - Each layer becomes a drawable with an initial mesh.  See :doc:`/artwork/importing`.
#. **Arrange** - Organize the parts and the stacking order in the Outliner and set the blend modes and masks.
#. **Mesh** - Regenerate the meshes of the drawables that need to bend with settings that suit them, then edit them by hand where needed.  See :doc:`/modelling/generate_mesh` and :doc:`/modelling/meshes`.
#. **Rig** - Wrap the meshes in deformers and key the parameters.  See :doc:`/rigging/index`.

Any step can be revisited later.  Regenerating a mesh keeps the rig that is on it.

.. seealso::

	* :doc:`/editors/viewport_2d/index`
	* :doc:`/editors/outliner`
	* :doc:`/rigging/index`
