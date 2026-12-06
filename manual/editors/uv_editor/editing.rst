***********
Editing UVs
***********

In Edit Mode the UV Editor changes the **texture coordinates** of a mesh, the UVs that decide which part of the picture each vertex shows.  Moving a vertex here does not move it in the 2D Viewport.  Instead the art slides, rotates, or stretches under the mesh.  Use it to fit a mesh to its art or to make two meshes share one piece of art, such as both eyes using one eye texture.

Edit Mode is shared by all editors.  Enter it with :kbd:`Tab` in the 2D Viewport and the UV Editor shows the meshes being edited.  See :doc:`/modelling/modes`.

.. figure:: /images/editors/uv_editing.png

	Editing a UV mesh, rotating with proportional editing turned on.

Selecting and Editing Elements
==============================

The selection and the select mode are shared with the 2D Viewport.

* **Selecting** - Click, box select (:kbd:`B`), circle select (:kbd:`C`), and select linked (:kbd:`L` and :kbd:`Ctrl-L`) work as they do in the viewport.  See :doc:`/modelling/selecting`.
* **Transforming** - :kbd:`G`, :kbd:`R`, and :kbd:`S` move, rotate, and scale the selected texture coordinates with the same axis locks and pivot as in the viewport.  The 2D Viewport updates as you move.  See :doc:`/modelling/transforming`.
* **UV cursor** - :kbd:`Shift`-right-click places the UV cursor, which works like the 2D cursor for pivots and snapping.

After a transform the operation strip shows its values.  See :doc:`/interface/operation_strip`.

Only the meshes that use the shown page or source layer can be edited.  If a mesh you are editing is not shown, switch to its page with the texture selector.  See :doc:`/editors/uv_editor/texture_selector`.

Mirroring
=========

Mirroring flips the selected texture coordinates around the pivot.  For example, duplicate a mesh and mirror its UVs to show the same art flipped.

The axis is that of the picture as shown.  Only the meshes on the shown picture are mirrored.

Mirror UVs Horizontally
-----------------------

.. admonition:: Reference
	:class: refbox

	:Mode: Edit Mode
	:Command palette: :guilabel:`Mirror UVs Horizontally`

Flips the selection left to right.  It is :guilabel:`Mirror X` in the context menu.

Mirror UVs Vertically
---------------------

.. admonition:: Reference
	:class: refbox

	:Mode: Edit Mode
	:Command palette: :guilabel:`Mirror UVs Vertically`

Flips the selection top to bottom.  It is :guilabel:`Mirror Y` in the context menu.

Snapping
========

The :kbd:`Shift-S` pie and the snap menu in the header snap the selected texture coordinates and the UV cursor:

* :guilabel:`Selection to Pixels` and :guilabel:`Cursor to Pixels` - Snap to the pixels of the shown picture.
* :guilabel:`Selection to Grid` and :guilabel:`Cursor to Grid` - Snap to the nearest minor line of the grid.  See :doc:`/editors/viewport_2d/overlays`.
* :guilabel:`Selection to Cursor` - Moves every selected coordinate onto the cursor.
* :guilabel:`Selection to Cursor (Keep Offset)` - Moves the selection so that its median is on the cursor.
* :guilabel:`Cursor to Selected` - Moves the cursor to the median of the selection.

In Object Mode the same choices move the art on its page instead.  See :doc:`/editors/uv_editor/placement` and :doc:`/modelling/snapping`.

Proportional Editing
====================

Proportional editing works as it does in the 2D Viewport: :kbd:`O` toggles it and :kbd:`Alt-O` toggles :guilabel:`Connected Only`.  The falloff and :guilabel:`Connected Only` are shared with the viewport.  See :doc:`/modelling/proportional_editing`.

The size of the influence is separate from the viewport's because it is measured in texels.  It is set with :guilabel:`Proportional Size` in the header or with the wheel during a transform.  Each page and source layer keeps its own size.  The size is not saved into the puppet file.

View-Only in Pose Mode
======================

In Pose Mode nothing in the UV Editor can be selected or moved.  You can still change the picture and navigate.  See :doc:`/modelling/modes`.

.. seealso::

	* :doc:`/editors/uv_editor/index`
	* :doc:`/modelling/snapping`
	* :doc:`/modelling/proportional_editing`
	* :doc:`/interface/pie_menus`
