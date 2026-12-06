************
Blend Shapes
************

A blend shape is a change that is added to an object at a value of a parameter.  A keyform sets what the object looks like at that value and a blend shape adds to whatever the object already looks like.  It is used for a smile that can be added to any face or a blush that can be added to any skin.  Blend shapes are supported by Cubism 4.2 compatible and later runtimes.

What They Are
=============

A blend shape belongs to one object and is driven by one parameter.  It has a few keys along the parameter and a **shape** at each key: For a drawable, how far each vertex moves; for a warp deformer, a lattice; for a rotation deformer, a pivot.  There is always a neutral key at the value 0 of the parameter, which adds nothing.  Between the keys the shape is blended and the result is added to what the keyform grid of the object gives at that pose.

Blend shapes differ from keyforms in two ways:

* **They add instead of replacing** - Several blend shapes on one object, driven by different parameters, are summed independently of each other.
* **They do not multiply the grid** - A keyform on a new parameter adds a whole row of cells to the keyform grid of an object.  A blend shape does not change the grid, so it gives an object a change without multiplying its keys.

A blend shape can also have **weight limits**, which Cubism calls blend shape limits.  A limit is a curve over another parameter that caps the weight of the shape.  With several limits the smallest cap is used.  Umamo keeps and applies the limits of an imported model, but it does not show or edit them at this time.

Creating the Parameter
======================

A blend shape is driven by a parameter of the blend shape kind.  Create one with :guilabel:`Add Blend Shape Parameter` in the :guilabel:`Add Parameter` menu or the context menu of the Parameters editor.  It is named ``New Parameter``, ranges from -1 to 1 and has a square thumb.  The entry is only available when the runtime target supports blend shape parameters, which is Cubism 4.2 compatible and later.  See :doc:`/rigging/parameters`.

Umamo cannot create the shapes that the parameter drives yet, so a new blend shape parameter does nothing until a model has shapes for it.  See `Current Limitations`_.

Viewing Blend Shapes
====================

Blend shapes play in every viewport as their parameter is moved.  The blend shapes of a model are shown in three places:

* **Properties** - The Data tab has a :guilabel:`Blend Shapes` section for a drawable or a deformer that has any.  It has a read-only line for each blend shape with the name of its parameter and its number of keys, such as ``Smile: 3 key(s)``.  See :doc:`/editors/properties/data_tab`.
* **Parameters** - The keys of blend shapes are drawn on the tracks of their parameters as squares, next to the circles of keyforms.  The marks come from every object in the model.  See :doc:`/editors/parameters`.
* **Keyform Sheet** - A :guilabel:`Blend Shape` track is shown under each object that has one for the targeted parameter.  Its square marks are read-only and cannot be selected, moved, or removed.  The :guilabel:`Blend Shape Tracks` filter hides these tracks.  See :doc:`/editors/keyform_sheet`.

.. figure:: /images/rigging/blend_shapes.webp

	The Blend Shapes section and the square key marks.

Interaction with Other Edits
============================

A blend shape is stored in the same space as its object, so the edits that change that space also update it:

* **Lattices** - Reshaping a lattice in Edit Mode, moving a whole warp in Object Mode and changing its resolution move or resample the blend shapes of the warp together with its keyforms.  See :doc:`/rigging/deformers`.
* **Meshes** - Merge, Connect, Rip, and Duplicate carry the blend shape of each vertex along with its keyforms.  Generate Mesh from Art blends the blend shapes of the old mesh into the new one.  See :doc:`/modelling/meshes` and :doc:`/modelling/generate_mesh`.
* **Posing** - Keying a lattice in Pose Mode stores the shape as shown minus the blend shapes of the warp at that pose, so the key only holds the lattice.  See :doc:`/rigging/posing_warps`.
* **Deleting a parameter** - Removes the blend shapes and the weight limits that used it.  See :doc:`/rigging/parameters`.

Version Gates
=============

To stay compatible with Cubism exports blend shapes are version gated based on the runtime target.  See :doc:`/files/runtime_targets`.

.. list-table::
	:header-rows: 1

	* - Feature
	  - Introduced in
	  - On an older target
	* - Blend shape parameters
	  - Cubism 4.2
	  - :guilabel:`Add Blend Shape Parameter` is hidden.  A MOC3 export writes the parameter as an ordinary one.
	* - Blend shapes on a drawable or a warp deformer
	  - Cubism 4.2
	  - A MOC3 export leaves the blend shapes out.
	* - Blend shapes on a part, a rotation deformer, or a glue
	  - Cubism 5.0
	  - A MOC3 export leaves out those of the parts and the rotation deformers.

The runtime target only limits what can be authored.  Nothing is removed from the puppet.  An UMA file and a CMO3 file store every blend shape and only a MOC3 export strips them.  The export reports what it left out.  See :doc:`/files/export_notices`.

Current Limitations
===================

* Blend shapes cannot be created, shaped, keyed, or removed individually in Umamo.  They come from an imported model and are kept, played and written back on export.  Only the parameter that drives them can be created.
* Weight limits are kept and applied, but cannot be viewed or edited.
* The Data tab lists the blend shapes of drawables and deformers, but not those of parts.

.. seealso::

	* :doc:`/rigging/parameters`
	* :doc:`/rigging/keyforms`
	* :doc:`/files/runtime_targets`
	* :doc:`/editors/properties/data_tab`
