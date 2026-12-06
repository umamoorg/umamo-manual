***********************
Reloading and Relinking
***********************

Artwork often changes while it is being rigged.  **Reloading** reads the artwork files again and applies what changed.  **Relinking** tells Umamo which layer a piece of art belongs to when it cannot work that out itself.

Changes to the artwork never destroy rig work.  Layers that match are updated in place, new layers are added, and anything that cannot be matched is left as it was and marked for review.

These commands are in the Sources editor.  See :doc:`/editors/sources`.

How Layers Are Matched
======================

The art of every drawable is bound to a layer of an artwork file by a **key** that is assigned when the file is imported.  See :doc:`/artwork/supported_formats` for what the key is in each format.  When a file is reloaded, each layer has one of four outcomes:

* **Matched** - The file has a layer with the same key.  The art is updated if its pixels changed.
* **Added** - The file has a raster layer that nothing is bound to.  It becomes a new drawable unless the layer is ignored.
* **Rebound** - The key is gone, but another layer in the file is similar enough to the lost one that the binding is moved to it.
* **Needs review** - The key is gone and no layer is similar enough.  Nothing is changed.  See `Needs Review`_.

Similarity is a score from 0 to 100% made from five signals:

.. list-table::
	:header-rows: 1

	* - Signal
	  - Weight
	  - Compares
	* - Name
	  - 35%
	  - The names of the layers.
	* - Folder
	  - 10%
	  - How much of the folder path is shared.
	* - Position
	  - 20%
	  - How much the layers overlap on the canvas.
	* - Size
	  - 10%
	  - The areas of the layers.
	* - Pixels
	  - 25%
	  - The pictures at a small size.

A layer with exactly the same pixels as the lost one scores 100%.  A binding is moved automatically at a score of **70%** or more, which can be changed with :guilabel:`Match Threshold` in the operation strip.  A lower scoring layer is kept as a suggestion on the row that needs review.

Reloading
=========

Reloading needs the artwork files to be at the paths recorded in the puppet.

* :guilabel:`Reload Artwork Files` - The button in the header of the Sources editor, or :guilabel:`Reload Artwork` in the command palette, reloads every file that can be found.
* :guilabel:`Reload This File` - In the :guilabel:`File Actions` menu of a file row.  Reloads only that file.

A notice reports how many tiles were updated, added, and matched and how many need review.

What a Reload Does
------------------

* A layer whose pixels changed gets a new tile with the new pixels.  The old pixels are kept so that the reload can be undone.
* A layer that changed size or position does not move its drawables.
* A new layer becomes a new drawable with a mesh, placed in the part for its folder if there is one.
* A layer that was erased to nothing keeps its art and is marked for review.
* The visibility of a layer is only applied if the visibility of the drawable has not been changed in Umamo.
* New tiles are packed into the gaps on the atlas pages.  See :doc:`/artwork/atlas_packing`.

After the reload, the :guilabel:`Reload Artwork` operation strip has :guilabel:`Match Threshold`, :guilabel:`Alpha Threshold`, and :guilabel:`Birth Mesh Margin`.  Changing one redoes the reload.  See :doc:`/interface/operation_strip`.

Meshes on Reload
----------------

* Meshes keep their vertices.  The texture coordinates are adjusted so that each vertex stays on the same pixel of the canvas.
* An untouched quad mesh on a drawable with no deformer is regenerated to fit the new art.
* Art that has grown past its mesh is not drawn outside of it.  The reload notice mentions this.  Use :guilabel:`Generate Mesh from Art` to make a new mesh.  See :doc:`/modeling/generate_mesh`.

Needs Review
============

A binding needs review when:

* The file no longer has the layer.  It was deleted, or it was renamed and it had a name-based key.
* The layer has been erased to nothing.
* The file was replaced with one that has no layer with this key.  See `Replace Artwork`_.
* The tile is bound to a file that the puppet does not list.

The tile keeps its art and its drawables continue to show it.  To resolve the binding, click the review button on its row in the Sources editor:

* :guilabel:`Accept` - Rebinds every tile that was bound to the lost layer to the suggested layer.
* :guilabel:`Relink Manually…` - Shows the layers of all files to choose from.
* :guilabel:`Leave for Now` - Does nothing.

.. admonition:: Screenshot needed
	:class: screenshot-needed

	:Show: The review menu open on a layer row of the Sources editor: the entry Accept with a layer name and a percentage, Relink Manually…, and Leave for Now, under a layer row with an amber link and the status text Needs review.
	:Setup: Add a layered file, rename a layer in the art program so that its key changes (a PSD without layer IDs works), reload, and click the review button of the flagged layer.
	:Crop: The Sources area and the open menu.
	:Save as: ``images/artwork/review_menu.png``
	:Caption: Reviewing a binding.

The :guilabel:`Needs Review` filter of the Sources editor lists only these rows.

Relinking
=========

Relinking binds a tile to a layer by hand.  In the Sources editor, choose a layer from the relink button of the tile, or drag a layer onto a tile or a tile onto a layer.  The art of the layer is loaded at the same time.

If the artwork file cannot be read, the layer is loaded from the layer images embedded in the CMO3 that the puppet came from or from the art stored in the puppet.  If neither has it, only the binding changes and the art stays the same.  A notice says which of these happened.

The mesh is handled as described in `Meshes on Reload`_.

Unbind
------

:guilabel:`Unbind` in the relink list removes the binding from a tile.  The tile and its art are kept and the tile moves to the :guilabel:`Unbound Art` group.  It is no longer updated by reloads.

Delete Art
----------

:guilabel:`Delete Art` in the relink list removes a tile from the atlas.  It is only available while no drawable uses the tile.  The next reload will add the layer back as a new drawable unless the layer is ignored.  See `Ignoring Layers`_.

Match Automatically
===================

:guilabel:`Match Artwork Automatically` scores every lost binding against the unbound layers of its file, the same as a reload does.  Bindings that score at or above the :guilabel:`Match Threshold` are moved and the rest are left with their best match as a suggestion.  It is the wand button in the Sources editor and is also in the command palette.

Use it after unbinding or relinking, or to try again with a different :guilabel:`Match Threshold` in the operation strip.  It also works when a file cannot be read by using the same fallbacks as relinking.

If a reload created a new drawable for a layer that turns out to be the lost one, matching moves the old binding to that layer and removes the new drawable.  A drawable is only removed if it has not been changed.

Replace Artwork
===============

:guilabel:`Replace Artwork…` in the :guilabel:`File Actions` menu of a file row points the source at a different file.  Use it when the file has been moved or renamed, saved in a different format, or replaced with a new version.

* Layers with the same keys as before are reloaded.
* Bindings that cannot be resolved by key are matched by score.
* The rest are marked for review.
* The position of the artwork on the canvas is kept.

A file in a different format will not have the same keys, so all of its bindings are matched by score.

Ignoring Layers
===============

A layer that should not be in the rig, such as a sketch or a reference, can be **ignored** so that reloading does not add it as a new drawable.

* Right-click an unbound layer in the Sources editor, or use the button at its end, and choose :guilabel:`Ignore Layer`.  :guilabel:`Stop Ignoring` removes the mark.
* Only a layer with no tile bound to it can be ignored.
* The mark is saved into the puppet file.
* The setting :guilabel:`When deleting art in the sources, also mark the layer as ignored` makes :guilabel:`Delete Art` ignore the layer as well.  See :doc:`/interface/settings`.

Missing Files
=============

The puppet file stores the path of each artwork file but not the file itself.  When a file can no longer be found:

* The Sources editor marks it with a red broken file icon.
* Reloading skips it.
* Relinking and matching still work by using the art stored in the puppet.
* The drawables, meshes, and keys are not affected.

Use :guilabel:`Replace Artwork…` to point the source at the new location of the file.  If the file no longer exists, the puppet can be left as it is.  Only reloading needs the file.

Undo and History
================

Every artwork operation is a single undo step.  Undoing a reload brings back the old art.  See :doc:`/editors/history`.

If the puppet is changed while an operation is being prepared, the operation is discarded.

.. seealso::

	* :doc:`/editors/sources`
	* :doc:`/artwork/source_watcher`
	* :doc:`/artwork/supported_formats`
	* :doc:`/modeling/generate_mesh`
