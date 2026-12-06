*****************
Importing Artwork
*****************

Importing a layered file or a flat image creates a drawable with a mesh for each layer, a part for each folder, and a texture atlas that holds the art.  The artwork can still be changed in your art program afterwards.  See :doc:`/artwork/relinking_and_reloading`.

Artwork is always **added to the open puppet**.  It never replaces it.  To start a rig from artwork, import into a new puppet.

.. admonition:: Screenshot needed
	:class: screenshot-needed

	:Show: The 2D Viewport just after a layered file was added to a new document: the model drawn from its layers, the Outliner beside it with the parts and drawables, and the operation strip in the corner of the viewport, open, with the title Import Artwork and its rows.
	:Setup: Start a new document, add a layered file of a character with a few folders, and press F9 to open the strip.
	:Crop: The whole window.
	:Save as: ``images/artwork/import_result.png``
	:Caption: A layered file added to a new document.

Ways to Import
==============

Import Artwork…
---------------

.. admonition:: Reference
	:class: refbox

	:Menu: :menuselection:`File --> Import --> Artwork…`
	:Shortcut: :kbd:`Ctrl-Shift-O`

Opens a file picker for the supported artwork formats.  See :doc:`/artwork/supported_formats`.

The same command is available from the first button in the header of the Sources editor and from the command palette.  See :doc:`/editors/sources`.

Drag and Drop
-------------

Drag one or more artwork files onto the window to import them one after the other.  If the first file dropped is not artwork, it is opened instead.

What Import Creates
===================

* **Drawables** - One for each raster layer that has art in it, named for the layer.  The opacity, visibility, and blend mode come from the layer.  The IDs are ``ArtMesh1``, ``ArtMesh2``, and so on.
* **Parts** - One for each folder, nested and ordered as in the file.  A hidden folder becomes a hidden part.  The IDs are ``Part1``, ``Part2``, and so on.
* **Meshes** - One for each drawable.  See `Initial Mesh and Parameter Template`_.
* **Atlas tiles** - One for each layer, holding the pixels of the layer and bound to it so that the layer can be found again when reloading.  See `Packing on Import`_.
* **Source** - A record of the file with its path and list of layers.  It is listed in the Sources editor and is used for reloading and relinking.

A clipping layer becomes a drawable that is masked by the layer it clips to.  A clipping layer with nothing to clip to is imported unclipped.  See :doc:`/modeling/blending_and_masking`.

A folder with a blend mode other than Normal or an opacity below 100% becomes a part that is composited as one layer with that blend mode and opacity.  See :doc:`/editors/properties/data_tab`.

Layers without pixels are skipped.  See `Import Notes`_.

First Artwork versus Added Artwork
==================================

The first artwork imported into a puppet also:

* Sets the **canvas** to the size of the file and puts the **world origin** at its center.
* Adds the **starter parameters** if the puppet has none.  See `Initial Mesh and Parameter Template`_.
* Turns on :guilabel:`Show source artwork` so that the viewport draws each drawable from its source layer instead of the atlas.  See :doc:`/editors/properties/document_tab`.

Artwork added later is placed on the existing canvas and does not change the canvas or the parameters.  Its position is set with:

:guilabel:`Align`
	Which part of the file's canvas is lined up with the same part of the puppet's canvas, such as :guilabel:`Center` or :guilabel:`Top Left`.  The default is set by :guilabel:`Align Added Artwork` in Settings.

:guilabel:`Offset X` and :guilabel:`Offset Z`
	Moves the art right and up from the aligned position in pixels.

The position is saved with the source, so reloading keeps the layers in the same place.

Artwork cannot be added to a puppet that was imported from a MOC3.  See :doc:`/artwork/index`.

Adjusting After Import
======================

After the import, its settings can be changed in the :guilabel:`Import Artwork` operation strip.  Click its title or press :kbd:`F9` to open it.  Changing a setting redoes the import.  See :doc:`/interface/operation_strip`.

.. list-table::
	:header-rows: 1

	* - Setting
	  - Description
	* - :guilabel:`Align`
	  - See above.  Only shown for added artwork.
	* - :guilabel:`Offset X`, :guilabel:`Offset Z`
	  - See above.  Only shown for added artwork.
	* - :guilabel:`Alpha Threshold`
	  - How opaque a pixel must be, from 1 to 255, to count as art when generating the mesh.  The default is 1.
	* - :guilabel:`Birth Mesh Margin`
	  - How far a quad mesh extends past its art, from 0 to 64 pixels.  The default is 2.

Initial Mesh and Parameter Template
===================================

These are in the :guilabel:`Import` category of :menuselection:`Edit --> Settings…`.  See :doc:`/interface/settings`.

:guilabel:`Initial Mesh`
	* :guilabel:`Generated from Art` - Each drawable gets a mesh that follows its art, using the :guilabel:`Mesh Generation Preset`.  This is the default.  A layer that cannot be meshed gets a quad instead.  See :doc:`/modeling/generate_mesh`.
	* :guilabel:`Quad` - Each drawable gets a single rectangle around its art.

:guilabel:`Parameter Template`
	* :guilabel:`Humanoid` - Adds the 39 standard Live2D parameters, such as ``ParamAngleX`` and ``ParamEyeLOpen``, with the IDs, ranges, and defaults that Live2D-compatible runtimes and face trackers expect.  This is the default.
	* :guilabel:`None` - Adds no parameters.

	A puppet that already has parameters keeps them.  See :doc:`/rigging/parameters`.

Packing on Import
=================

New art is packed onto the atlas pages as part of the import.  Art that is already on the pages is not moved.

The puppet's page size is used, which is 4096 pixels for a new puppet.  If a layer is too large, pages of 8192 pixels are tried.  A layer that still does not fit is left unpacked and is drawn from its source layer.  See :doc:`/artwork/atlas_packing`.

Import Notes
============

When something could not be imported as it was in the file, the status bar says ``Artwork imported with notes.  See the log.`` and the log has a line for each note beginning with ``add artwork:``.  See :doc:`/editors/logs`.

Notes are written when:

* A layer has no pixels, such as a text, vector, fill, or adjustment layer, or has no opaque pixels.  It is skipped.
* A layer or folder uses a blend mode that Umamo does not have.  It is imported as Normal or as the nearest mode.  See :doc:`/artwork/supported_formats`.
* A clipping layer or folder has nothing to clip to.  It is imported unclipped.
* A Krita layer has a color channel turned off.  It is imported with all channels.
* A layer could not be packed.  It is left unpacked.
* A layer could not be meshed automatically.  It gets a quad.

If the file has no layers with pixels or is not a recognized format, nothing is imported and a notice says why.  See :doc:`/troubleshooting/common_messages`.

.. seealso::

	* :doc:`/artwork/supported_formats`
	* :doc:`/editors/sources`
	* :doc:`/modeling/generate_mesh`
	* :doc:`/artwork/atlas_packing`
	* :doc:`/interface/settings`
