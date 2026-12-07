****************
Texture Selector
****************

Two controls at the left of the UV Editor's header choose which picture is shown.  The **texture selector** chooses a page or the source layer and **Find by Artwork** finds a drawable by its artwork layer.  The choice is per area, so two UV Editors can show different pages side by side.

.. figure:: /images/areas/uv_texture_selector.png

	The texture selector.

Pages and Source Layers
=======================

The selector button is labeled with what the area currently shows.  Click it to open the list:

:guilabel:`Follow Selection`
	Shows the page of the drawable you are working on.  This is the default.  See `Follow Selection`_.

:guilabel:`Source Layer`
	Shows the artwork layer of the drawable you are working on as it was before it was packed.  Only listed when the puppet has source artwork, which a model opened from a MOC3 does not.

``Page 1 · 2048 × 2048 · 14 drawables``
	One entry for every page of the atlas with its size and the number of drawables that use it.  Choosing a page keeps the area on that page regardless of the selection.

The choice is saved into the puppet file.

Follow Selection
================

The shown page follows the drawable you are working on, which is the first of:

#. The active mesh in Edit Mode.
#. The active drawable of the selection.
#. The first drawable that has a mesh.

If the drawable is not on any page, the area shows an empty square with the wireframe of its mesh.

:guilabel:`Source Layer` follows the same drawable.

Find by Artwork
===============

The magnifier button opens a searchable list of the layers of the source artwork.  Choosing a layer selects the first drawable that uses it, replacing the selection.  This is useful when you know the layer, but not the name of the drawable.

Each entry shows the layer name, its size, and how many drawables use it, such as ``Eye L · 256 × 256 · 2 drawables``.  Layers that no drawable uses are dimmed.

The button is only shown when the puppet has source artwork.

Texture Page Commands
=====================

These commands are in the command palette and act on the UV Editor under the pointer.  They have no default shortcut.  See :doc:`/interface/keymap`.

:guilabel:`Next Texture Page`, :guilabel:`Previous Texture Page`
	Shows the next or previous page, wrapping around at the ends.

:guilabel:`Texture Page: Follow Selection`
	Returns to :guilabel:`Follow Selection`.

Atlas Display versus Source Artwork
===================================

* **Page** - The atlas texture that the model is rendered from.  Art can be moved, rotated, scaled, and pinned on a page.  See :doc:`/areas/uv_editor/placement`.
* **Source layer** - The artwork as it came from the file before it was packed, shown as the whole layer.

Texture coordinates can be edited on either.  Art can only be placed on a page.

You can edit the texture coordinates over either.  An edit on the source layer is converted back through the place of the art on its page.  You cannot move the art over a source layer and the UV Editor will show the notice ``Show an atlas page in the UV Editor area to move placements.``  Show a page to move art.

The :guilabel:`Show source artwork` setting of the puppet is separate.  It decides what the viewports draw the model from, and has no effect on the UV Editor.  See :doc:`/areas/properties/puppet_tab`.

Pinned Selections That No Longer Exist
======================================

If the chosen page no longer exists, such as after a repack that needed fewer pages, the area falls back to :guilabel:`Follow Selection`.  The choice is remembered and is used again if the page comes back.

:guilabel:`Source Layer` falls back to the page when the drawable has no layer and to :guilabel:`Follow Selection` when the puppet has no source artwork.

.. seealso::

	* :doc:`/areas/uv_editor/index`
	* :doc:`/artwork/atlas_packing`
	* :doc:`/areas/properties/puppet_tab`
