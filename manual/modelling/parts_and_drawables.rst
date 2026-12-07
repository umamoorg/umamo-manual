*******************
Parts and Drawables
*******************

A model is made of **drawables**, which are pieces of art with a mesh, **parts**, which group them, and **deformers**, which move them.  Deformers are covered in :doc:`/rigging/deformers`.

Two Hierarchies
===============

Every drawable belongs to two separate trees:

* **Organization tree** - Made of parts and drawables.  A part holds drawables and other parts in order, and a drawable is in exactly one part or at the top level.  This tree sets how the art is stacked and what is shown or hidden together.  The top of the list is the front.
* **Deformer chain** - Made of deformers.  A drawable has one **parent deformer** or none, and so does a deformer.  This tree sets how the art moves: a drawable follows its parent deformer, which follows its own parent, and so on.  See :doc:`/rigging/deformers`.

Moving a drawable to another part changes its stacking and visibility, but does not move it.  Changing its parent deformer changes how it moves, but not where it is stacked.

The Outliner shows both trees: the deformer chain is under the :guilabel:`Armature` and the organization tree is under the parts.  In the Properties area, the :guilabel:`Parent Part` and :guilabel:`Parent Deformer` fields of the Object tab set each one.  See :doc:`/areas/outliner` and :doc:`/areas/properties/object_tab`.

.. figure:: /images/modelling/two_hierarchies.png

	A drawable in the organization tree, and in the deformer chain.

Parts
=====

A part is a folder.  Importing artwork creates one for each folder in the file.  Like a drawable, a part has a name and can be hidden or made unselectable.  The settings below are in the Data tab of the Properties area.  See :doc:`/areas/properties/data_tab`.

Group Mode
----------

How the contents of a part are stacked with the rest of the model:

:guilabel:`Pass Through`
	The part does not affect stacking.  Each drawable inside it stacks by its own draw order with the drawables around the part.

:guilabel:`Grouped`
	The part and its contents take one place in the stack at the draw order of the part.  The drawables inside are stacked among themselves and nothing outside can come between them.

:guilabel:`Isolated`
	The same as :guilabel:`Grouped`, and the part is also drawn as one layer with the opacity, blend mode, colors, and masks of the part.  This is called offscreen drawing in Cubism 5.3.  See :doc:`/modelling/blending_and_masking`.

A part imported from a folder is :guilabel:`Pass Through`, unless the folder has a blend mode other than Normal or an opacity below 100%.  See :doc:`/artwork/importing`.

Draw Order
----------

Where the part stacks, as a whole number from 0 to 1000.  The default is 500 and higher is in front.  It only applies when the group mode is :guilabel:`Grouped` or :guilabel:`Isolated`.  The draw order can be keyed on parameters.

Guide Part
----------

A **guide part** is a part that is only a reference, such as the sketch that the character was drawn from.  It is shown in Umamo, but a MOC3 export omits it by default along with everything inside it.  Its row in the Outliner is dimmed.

Delete versus Delete Hierarchy
------------------------------

Both are in the row menu of a part in the Outliner.  Neither asks for confirmation.

:guilabel:`Delete`
	Removes the part and keeps its contents, which move up into the parent of the part.

:guilabel:`Delete Hierarchy`
	Removes the part and everything inside it.

Drawables
=========

A drawable is one piece of art with its mesh.  Its settings are in the Data tab of the Properties area.  The settings for stacking are described here and the settings for blending and masking are in :doc:`/modelling/blending_and_masking`.  See :doc:`/areas/properties/data_tab`.

Draw Order
----------

Where the drawable stacks, from 0 to 1000.  The default is 500 and higher is in front.  The draw order can be keyed on parameters.  Unlike the draw order of a part it can have a fraction, because it is blended between keys.

When two drawables have the same draw order, the one higher in the Outliner is in front.  Inside a part that is :guilabel:`Grouped` or :guilabel:`Isolated`, a drawable only stacks among the contents of that part.

Cull Back Faces
---------------

A deformation can fold part of a mesh over so that its back faces the viewer.  By default the folded part is drawn mirrored.  With :guilabel:`Cull Back Faces` on, it is not drawn.

Parent Deformer
---------------

The deformer that moves the drawable.  Set it with the :guilabel:`Parent Deformer` field of the Object tab, by searching for a name or by picking the deformer in a 2D Viewport or the Outliner.  :guilabel:`Create Warp Deformer` wraps the selection in a new deformer instead.  A drawable cannot be dragged onto a deformer in the Outliner.

When the parent deformer is changed, the drawable keeps its rest position because :guilabel:`Keep in Place` in the operation strip is on by default.  Turn it off and the drawable keeps its values and follows the new parent.  See :doc:`/areas/outliner` and :doc:`/rigging/deformers`.

Visibility and Selectability
============================

Each part, drawable, and deformer can be shown or hidden, and each object can be made unselectable in the viewport.  Both are set with the **eye** and **pointer** columns of the Outliner.  See :doc:`/areas/outliner`.

Hiding a part hides everything inside it regardless of their own visibility.  Hiding a drawable hides only that drawable.  Visibility is only a display setting: a hidden drawable is still part of the model and still moves with its deformers.  Hiding a deformer hides its lattice only.  See :doc:`/rigging/deformers`.

An object that is not selectable is skipped when clicking and box selecting in the viewport.  It can still be selected in the Outliner.

Toggle Visibility
-----------------

.. admonition:: Reference
	:class: refbox

	:Mode: Object Mode
	:Menu: Context menu
	:Shortcut: :kbd:`H`

Shows or hides the selection.  The active object is toggled and the rest of the selection is set to match it.

The shortcut works in every mode, but the context menu only has the entry in Object Mode.

Hide Unselected
---------------

.. admonition:: Reference
	:class: refbox

	:Mode: Object Mode
	:Menu: Context menu
	:Shortcut: :kbd:`Shift-H`

Hides every part and drawable outside the selection.  A branch with nothing selected in it is hidden at its topmost part.  Deformers are left shown.  It is one undo step and it does nothing when nothing is selected.

Unhide All
----------

.. admonition:: Reference
	:class: refbox

	:Mode: Object Mode
	:Menu: Context menu
	:Shortcut: :kbd:`Alt-H`

Shows every part, drawable, and deformer again, as one undo step.  The selection stays as it is.

Duplicate and Delete
====================

:guilabel:`Duplicate` on :kbd:`Shift-D` in Object Mode copies each selected drawable that has a mesh and each selected warp deformer.  A copy is named for the original with a number added, such as ``.001``, and is placed directly after the original in the same part and under the same deformer.  It shares the art of the original.  Parts are not copied.  To copy the contents of a part, select them with :guilabel:`Select Hierarchy` in the Outliner and then duplicate.  See :doc:`/modelling/meshes`.

To delete a drawable, use :guilabel:`Delete` in its row menu in the Outliner.  Deleting a drawable does not remove the art from its copies.  See :doc:`/areas/outliner`.

.. seealso::

	* :doc:`/areas/outliner`
	* :doc:`/areas/properties/data_tab`
	* :doc:`/modelling/blending_and_masking`
	* :doc:`/rigging/deformers`
