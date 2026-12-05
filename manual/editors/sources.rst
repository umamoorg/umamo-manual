*******
Sources
*******

The Sources editor lists the artwork files that the puppet was made from, their layers, and the drawables that use them.  Use it to see what is bound to what, to reload files changed in your art program, and to repair broken bindings.  See :doc:`/artwork/relinking_and_reloading` for what bindings are and how reloading works.

.. admonition:: Screenshot needed
	:class: screenshot-needed

	:Show: The Sources editor with its header and a table: one artwork file, open, with its layers, one layer open to show a piece of art and the drawable under it, one layer with an amber status icon and the review button, and the Unbound Art group at the end.
	:Setup: Import a layered file, change the name of a layer in the art program, reload, and open the Sources editor.
	:Crop: The Sources area, with its header.
	:Save as: ``images/editors/sources.png``
	:Caption: The Sources editor.

Reading the Table
=================

The table is a tree with four levels:

#. **Artwork files** used by the puppet.
#. **Layers** that the file had the last time it was read.
#. **Tiles** bound to each layer.  A tile is one piece of art in the puppet's atlas.
#. **Drawables** that use each tile.

The :guilabel:`Unbound Art` group at the end lists the tiles that are not bound to a layer or are bound to a file that the puppet does not list.

Click the arrow of a row to open or close it.  Which rows are open is saved into the puppet file.

Header Controls
===============

From left to right the header has the :guilabel:`Import Artwork…` button, the search field, the :guilabel:`Match Automatically` button, the :guilabel:`Reload Artwork Files` button, and the :guilabel:`Filters` button.  They only appear while a puppet is open.

Import Artwork
--------------

Opens the import dialog, the same as :guilabel:`Import Artwork…` in the File menu.  See :doc:`/artwork/importing`.

Search
------

Shows only the rows whose name contains the search text, ignoring case, along with the rows above them.  Every row is held open while searching.  The search text is not saved into the puppet file.

Match Automatically
-------------------

Reads every file and rebinds tiles whose layers are gone to the best matching layers.  Matches below the :guilabel:`Match Threshold` in the operation strip are not made and are left as suggestions on the rows that need review.  See `Reviewing a Binding`_.

Reload Artwork Files
--------------------

Reloads every artwork file that can still be found.  A notice reports what changed.

The button shows an alert mark when files have changed on disk and are waiting to be reloaded.  This happens when :guilabel:`Watch Artwork Files` is set to :guilabel:`Notify Only` or when a file was edited while the puppet file was closed.  See :doc:`/artwork/source_watcher`.

Filters
-------

The :guilabel:`Filters` button has a checkbox for each kind of row:

:guilabel:`Bound`
	Layers that have a tile bound to them.

:guilabel:`Unbound`
	Layers with no tile bound to them, including ignored layers, and tiles that are not bound to a layer.

:guilabel:`Missing Files`
	Files that can no longer be found, along with everything under them.

:guilabel:`Needs Review`
	Bindings that a reload could not resolve.  See `Reviewing a Binding`_.

All four are on by default and the choice is saved into the puppet file.  The button's icon changes while a filter is off.

Row Types and Columns
=====================

Every row has an arrow, an icon, a name with a line of detail, and a button at its end.

.. list-table::
	:header-rows: 1

	* - Row
	  - Detail
	  - Button
	* - File
	  - The format and number of layers, such as ``PSD · 24 layers``
	  - :guilabel:`File Actions`
	* - Layer
	  - The size and the position of the top left corner, such as ``512 × 640 at 120, 48``
	  - :guilabel:`Layer Actions` for an unbound or ignored layer, or the review button for a layer that needs review
	* - Tile
	  - The page that the art is packed on, such as ``page 2``
	  - The relink button
	* - Drawable
	  - None
	  - None

Layer positions are measured from the top left corner of the file, as art programs show them.  They can be measured from the world axes instead.  See `Related Settings`_.

Status Indicators
=================

The icon of a row shows its status and its tooltip describes it.  Green is resolved, amber needs attention, and red is unbound or missing.

.. list-table::
	:header-rows: 1

	* - Status
	  - Row
	  - Meaning
	* - Present
	  - File
	  - The file is where the puppet expects it.
	* - Missing
	  - File
	  - The file can no longer be found.
	* - Unknown
	  - File
	  - The puppet has no path for the file or the path could not be checked.
	* - Bound
	  - Layer
	  - A tile is bound to the layer by a key from the file format.  The binding does not depend on the layer name.
	* - Bound by name
	  - Layer
	  - A tile is bound by the name and position of the layer.  The binding breaks if either changes.
	* - Unbound
	  - Layer, group
	  - No tile is bound to the layer.
	* - Needs review
	  - Layer
	  - The file no longer has the layer, the layer is now empty, or a replacement file has no layer for the binding.  The tile keeps its art until you decide.
	* - Needs review
	  - Tile
	  - The tile is bound to a file that the puppet does not list.
	* - Ignored
	  - Layer
	  - The layer is skipped when reloading.
	* - Unplaced
	  - Tile
	  - The tile is in the puppet but not on an atlas page.

Row Actions
===========

File Actions
------------

Right-click a file or click the button at its end.

:guilabel:`Replace Artwork…`
	Points the file entry at a different file.  Bindings that the new file cannot resolve are marked for review.

:guilabel:`Reload This File`
	Reloads only this file.

Layer Actions
-------------

Right-click an unbound or ignored layer or click the button at its end.

:guilabel:`Ignore Layer`
	Reloading will not create a drawable for this layer.  Use it for guide layers such as a sketch.

:guilabel:`Stop Ignoring`
	Removes the ignore mark.

Relinking a Layer
-----------------

The button on a **tile** opens a searchable list of the layers of every file.  Choose a layer to bind the tile to it.  The art of the layer is loaded from its file if the file can be read.

The list also has:

* :guilabel:`Unbind` - Removes the binding from the tile.  Only shown while the tile is bound.
* :guilabel:`Delete Art` - Removes the tile from the atlas.  Only shown while no drawable uses the tile.

Reviewing a Binding
-------------------

A layer that needs review has an amber link button at its end that opens a menu:

* :guilabel:`Accept` - Rebinds the tiles to the suggested layer, shown with its confidence such as ``Accept Hair Front (91%)``.  If a reload already created a new drawable for the suggested layer, accepting also removes that drawable.  Not shown when there is no suggestion.
* :guilabel:`Relink Manually…` - Shows the list of layers to choose from.
* :guilabel:`Leave for Now` - Closes the menu.

The tile keeps its current art until the review is resolved.

Drag and Drop to Rebind
=======================

Press and hold a layer or tile for a moment to pick it up, then drop a layer on a tile or a tile on a layer to bind them.  Valid targets are outlined while dragging.  Press :kbd:`Escape` to cancel.

Layers that are ignored or need review cannot be dragged or dropped on.

Selecting Drawables and Hover Previews
======================================

Click a row to select its drawables in every editor:

* **Drawable** - Selects that drawable.
* **Tile** - Selects every drawable that uses the tile.
* **Layer** - Selects every drawable that uses a tile bound to the layer.

The rows of selected drawables are highlighted.

Hover over a layer, tile, or drawable for a moment to see a preview of its art.  An unbound layer has no preview.

Related Settings
================

These are in the :guilabel:`Import` category of :menuselection:`Edit --> Settings…`.  See :doc:`/interface/settings`.

:guilabel:`Watch Artwork Files`
	Whether a changed file is reloaded automatically, only reported, or left alone.  See :doc:`/artwork/source_watcher`.

:guilabel:`When deleting art in the sources, also mark the layer as ignored`
	Stops deleted art from coming back on the next reload.

:guilabel:`In the Sources area, measure layer positions from the world axes`
	Shows layer positions relative to the world axes, such as ``512 × 640 at 12.5 x, 30.0 z``.

.. seealso::

	* :doc:`/artwork/importing`
	* :doc:`/artwork/relinking_and_reloading`
	* :doc:`/artwork/source_watcher`
	* :doc:`/interface/settings`
