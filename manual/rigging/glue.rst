****
Glue
****

.. admonition:: Not yet available
	:class: caution

	This feature is not available in Umamo yet.  This page records its current status.

Glue is a Cubism feature that welds two drawables together along a seam.  Umamo keeps the glue of an imported model, plays it, and writes it back on export, but it cannot create or edit glue yet.

What Glue Does
==============

Two pieces of art that meet along an edge, such as two strips of a ponytail or the seam of a sleeve, are deformed separately, so the seam can come apart as they move.  A **glue** joins them.  It is a list of pairs of vertices along the seam, one from each mesh.  After both meshes are deformed, the vertices of each pair are pulled toward each other by a weight that each side has, scaled by the **intensity** of the glue.

The intensity ranges from 0, which welds nothing, to 1, which welds fully.  It can be keyed on a parameter so that a seam is glued at one pose and free at another.  A glue without keys has an intensity of 1.

A glue does not belong to a part or a deformer and cannot be selected.  It is named for the two drawables that it joins, such as ``Hair Front ↔ Hair Back``.

What You Can Do Today
=====================

The glue of an imported model is kept and used:

* **Import and export** - The glue of a CMO3 or a MOC3 is imported, and :guilabel:`Export CMO3` and :guilabel:`Export MOC3` write it back.  A glue that uses a drawable that is left out of the export is dropped, and the export report says so.  See :doc:`/files/cubism_interchange` and :doc:`/files/export_notices`.
* **Playback** - The viewport welds the seams as the model moves.  The glue is kept when the meshes that it joins are regenerated, keyed, or reparented.
* **Intensity keys** - The Keyform Sheet has an owner row for each glue that is keyed.  Its keys can be inserted, moved, and removed like any others.  See :doc:`/areas/keyform_sheet`.
* **Regenerating meshes** - :guilabel:`Generate Mesh from Art` keeps the glued vertices.  A mesh with most of its vertices glued is skipped with a notice, because regenerating it would change how it follows the mesh that it is glued to.  :guilabel:`Generate Quad Mesh` extends past any glued vertex.  See :doc:`/modelling/generate_mesh`.
* **Deleting a drawable** - Removes the glue of that drawable.

A glue cannot be created, selected, edited, or deleted by itself, and its intensity has no field in the Properties area.  A copy made with Duplicate is not glued to anything.

Planned
=======

Editing glue is planned for later:

* Tools to create a glue between two drawables and to edit its pairs and weights.
* A place in the interface to select a glue and edit its intensity.  Where a glue should be listed in the Outliner is not decided, because it does not belong to a part or a deformer.
* Better handling of a vertex that is in more than one glue.  At present only one pair is welded for each vertex.

.. seealso::

	* :doc:`/modelling/meshes`
	* :doc:`/modelling/generate_mesh`
	* :doc:`/files/cubism_interchange`
