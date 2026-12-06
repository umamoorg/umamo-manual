*************
Atlas Packing
*************

The **atlas** is the set of textures that the model is drawn from, with many pieces of art arranged side by side on each one.  Packing arranges the art on the pages of the atlas.  It happens automatically when artwork is imported and can be redone at any time with different settings.

The atlas pages are what a Cubism runtime draws the model from and what a MOC3 export writes.  Poorly packed pages make a model larger and slower, and art that is too close together can cause fringes at the edges.

.. admonition:: Screenshot needed
	:class: screenshot-needed

	:Show: An atlas page in the UV Editor, with the pieces of art packed on it and a visible gutter between them, and the Repack Atlas strip open beside it with its nine rows.
	:Setup: Add a layered file with many layers, run Repack Atlas from the command palette, and open the strip with F9.
	:Crop: The UV Editor area.
	:Save as: ``images/artwork/atlas_repack.png``
	:Caption: Repacking the atlas.

Atlas Pages and Tiles
=====================

* **Tile** - One piece of art, which is one layer of an artwork file trimmed to the area that has art in it.
* **Page** - A texture that holds tiles.  A model can have several pages.
* **Placement** - The position, rotation, and scale of a tile on its page.  It is saved into the puppet file and written on export.
* **Gutter** - The empty margin around each tile that keeps neighboring art from bleeding into it when the texture is filtered.
* **Extrusion** - The edge pixels of a tile copied outward into the gutter to hide seams.

A tile also reserves the area that its meshes cover, so a mesh that extends past its art does not show the art of a neighboring tile.

The art of every tile is stored in the puppet file, so the pages can be rebuilt at any time.  The pages are shown in the UV Editor.  See :doc:`/editors/uv_editor/index`.

Automatic Packing
=================

Art is packed automatically when:

* **Artwork is imported** - The new tiles are packed into the gaps around the art that is already on the pages.
* **A reload, relink, or match brings in new art** - The changed tiles are packed the same way.

Existing art is never moved by automatic packing.  Use :guilabel:`Repack Atlas` to arrange everything again.  See :doc:`/artwork/importing` and :doc:`/artwork/relinking_and_reloading`.

Repack Atlas
============

.. admonition:: Reference
	:class: refbox

	:Menu: Command palette

Arranges every tile again from scratch on new pages and updates the texture coordinates of the meshes to match.  The model looks the same afterwards.

Use it when art added over time has left gaps, after changing the gutter or page size, after placing art by hand, or before exporting.

It is not available for a model imported from a MOC3, which has no tiles, or for a puppet whose texture coordinates address the source artwork instead of the pages.  See :doc:`/files/cubism_interchange`.

If the model is changed while the repack is running, the repack is canceled and nothing is applied.

Pack Options
------------

After the repack, its options can be changed in the :guilabel:`Repack Atlas` operation strip.  Click its title or press :kbd:`F9` to open it.  Changing an option repacks again, so you can try different settings and see the result in the UV Editor.  See :doc:`/interface/operation_strip`.

.. list-table::
	:header-rows: 1

	* - Option
	  - Default
	  - Description
	* - :guilabel:`Max Page Size`
	  - The largest page of the puppet, or 4096
	  - The largest side a page may have in pixels: 1024, 2048, 4096, 8192, or 16384.
	* - :guilabel:`Gutter`
	  - 2
	  - The empty space around each tile and along the page edge, from 0 to 64 pixels.
	* - :guilabel:`Extrude`
	  - 2
	  - How many pixels of each tile's edge are copied outward into the gutter.  Limited to the size of the gutter.
	* - :guilabel:`Allow Rotation`
	  - Off
	  - Allows tiles to be rotated by 90 degrees to fit more onto a page.
	* - :guilabel:`Keep Pinned Tiles`
	  - On
	  - Leaves pinned art in place and packs the rest around it.  See `Pinned Tiles`_.
	* - :guilabel:`Power-of-Two Pages`
	  - On
	  - Rounds the width and height of each page up to a power of two.
	* - :guilabel:`Square Pages`
	  - On
	  - Makes every page square.
	* - :guilabel:`Shrink Pages`
	  - On
	  - Sizes each page to the art it holds instead of always using the maximum size.
	* - :guilabel:`Alpha Threshold`
	  - 1
	  - How opaque a pixel must be, from 1 to 255, to count as art when trimming the empty border of each tile.

The options of the last repack are remembered until Umamo is closed.  :guilabel:`Max Page Size` is only remembered for the same puppet.

Pinned Tiles
------------

With :guilabel:`Keep Pinned Tiles` on, pinned tiles stay at their placement and the other tiles are packed around them.  With it off, pinned tiles are packed like the rest but stay pinned.

Tiles are pinned in the UV Editor with :kbd:`P` and unpinned with :kbd:`Alt-P`.  See :doc:`/editors/uv_editor/placement`.

Manual Placement
================

Art can be moved, rotated, scaled, and pinned by hand on its page in the UV Editor in Object Mode.  See :doc:`/editors/uv_editor/placement`.

Repacking discards the manual placement of art that is not pinned.  Pin the art that you want to keep in place.

When a Repack Is Refused
========================

If a tile that a drawable uses cannot be placed, nothing is repacked.  A report lists the tiles that could not be packed with a reason for each.  The reasons are also written to the log.

.. list-table::
	:header-rows: 1

	* - Reason
	  - What to do
	* - ``Drawable mesh is larger than the atlas page size.``
	  - Raise :guilabel:`Max Page Size`, lower the gutter, or make the layer smaller.
	* - ``Source artwork layer has no opaque pixels.``
	  - Lower :guilabel:`Alpha Threshold` or delete the drawable.
	* - ``Source artwork layer is below the minimum opaque coverage.``
	  - The layer has too few opaque pixels to pack.
	* - ``Source artwork layer could not be decoded.``
	  - Reload or relink the layer.
	* - ``Drawable's current placement could not be inverted.``
	  - The placement is invalid, such as a scale of zero or a page that no longer exists.  Fix the placement in the UV Editor.
	* - ``Pinned placement does not fit inside the maximum page size.``
	  - Unpin the tile or raise :guilabel:`Max Page Size`.

A tile that no drawable uses never blocks a repack.  If it cannot be packed it is removed from the pages.

Source Artwork Display and Export
=================================

The viewports can draw the model from the **atlas pages**, as a runtime would, or from the **source layers**.  This is chosen with the :guilabel:`Show source artwork` setting of the puppet, which is turned on by the first import.  Turn it off to check the model for seams and bleeding as it will look from the pages.  See :doc:`/editors/properties/document_tab`.

On export:

* **MOC3** - The pages are written as the textures of the model.  See :doc:`/files/exporting`.
* **CMO3** - The artwork layers are written along with their placement on the atlas.  See :doc:`/files/cubism_interchange` and :doc:`/files/export_notices`.

The atlas Command-Line Tool
===========================

The ``atlas`` command packs the layers of an artwork file into pages without opening Umamo.  It has fewer options and does not support pins.  See :doc:`/command_line/atlas`.

.. seealso::

	* :doc:`/editors/uv_editor/placement`
	* :doc:`/editors/uv_editor/texture_selector`
	* :doc:`/command_line/atlas`
	* :doc:`/artwork/importing`
