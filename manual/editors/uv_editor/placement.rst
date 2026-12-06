*************
Art Placement
*************

When artwork is packed into an atlas, each piece of art is given a position, rotation, and scale on a page.  This is its **placement** and a piece of art with a placement is a **tile**.  In Object Mode the UV Editor lets you move, rotate, and scale art on its page and **pin** it so that it stays where you put it.

Changing a placement does not change how the model looks in the 2D Viewport.  The meshes that use the art follow it.

.. figure:: /images/editors/uv_placement.png

	Moving art on its page.

Picking Islands
===============

Every visible mesh with art on the shown page is drawn as an **island**.  Selecting an island selects its drawable in every editor.

* **Click** - Selects the drawable.  :kbd:`Shift`-click or :kbd:`Ctrl`-click adds it to the selection or removes it.  Clicking empty space clears the selection.
* :kbd:`Alt`-click - Chooses among the islands that overlap under the pointer.
* **Drag** - Selects every island inside the box.  :kbd:`Shift` adds to the selection.

Where islands overlap, the one with opaque art under the pointer is picked first.  Objects that are hidden or not selectable are skipped.

Art that is shared by several drawables moves with all of them.

Moving, Rotating, and Scaling Art
=================================

Select the drawables whose art you want to place and with the pointer over the UV Editor press :kbd:`G` to move, :kbd:`R` to rotate, or :kbd:`S` to scale.  Click or press :kbd:`Enter` to confirm.  Press :kbd:`Escape` or right-click to cancel.  The axis locks work as they do for other transforms.  See :doc:`/modelling/transforming`.

* Art moves in whole pixels of the page.
* Rotating and scaling use the pivot chosen with :guilabel:`Pivot Point` in the header.  See :doc:`/interface/pie_menus`.
* The Snap pie on :kbd:`Shift-S` can snap the art to the pixels of the page, the grid, or the cursor.

After confirming, the operation strip shows the values of the transform, which can be changed to redo it.  See :doc:`/interface/operation_strip`.

A notice explains the reason when art cannot be transformed:

* The editor is showing a source layer instead of a page.
* The selected art is on a different page or is not on a page at all.
* The selected art is pinned.  See `Pinning`_.
* The puppet has no source artwork to rebuild the page from.

If the selection has both pinned and unpinned art, only the unpinned art is moved.

Pinning
=======

Pinned art cannot be moved by hand and is left in place when the atlas is repacked, as long as :guilabel:`Keep Pinned Tiles` is on.  Pins are saved into the puppet file.  The pin can also be set with the :guilabel:`Pinned` checkbox in the Data tab of the Properties editor.  See :doc:`/editors/properties/data_tab`.

Pin Art Placement
-----------------

.. admonition:: Reference
	:class: refbox

	:Mode: Object Mode
	:Command palette: :guilabel:`Pin Art Placement`
	:Shortcut: :kbd:`P`

Pins the art of the selected drawables.

Unpin Art Placement
-------------------

.. admonition:: Reference
	:class: refbox

	:Mode: Object Mode
	:Command palette: :guilabel:`Unpin Art Placement`
	:Shortcut: :kbd:`Alt-P`

Unpins the art of the selected drawables.

Placement Warnings
==================

While art is being moved, the badge at the top of the area warns about two problems:

* ``Overlapping`` - The art overlaps another piece of art.  Meshes will show pixels that belong to the other piece.
* ``Off page`` - Opaque pixels of the art extend past the edge of the page and will be cropped.

The warnings do not prevent you from confirming.  Repacking the atlas clears overlaps.  See `Relation to Atlas Packing`_.

Placement Fields in the Sidebar
===============================

The :guilabel:`Item` tab of the sidebar has the placement as number fields: :guilabel:`X` and :guilabel:`Y` in pixels from the top left of the page, :guilabel:`Angle`, :guilabel:`Scale X`, and :guilabel:`Scale Y`.  The fields are disabled when the art cannot be moved.  See :doc:`/editors/viewport_2d/sidebar`.

Relation to Atlas Packing
=========================

Atlas packing arranges the art on pages automatically when artwork is imported and when :guilabel:`Repack Atlas` is used.  Placement is for adjusting individual pieces by hand afterwards.

Repacking moves all art that is not pinned, so pin the pieces that you have placed by hand before repacking.  See :doc:`/artwork/atlas_packing`.

.. seealso::

	* :doc:`/editors/uv_editor/index`
	* :doc:`/artwork/atlas_packing`
	* :doc:`/editors/viewport_2d/sidebar`
	* :doc:`/modelling/transforming`
