*********
UV Editor
*********

The UV Editor shows a texture of the model with the meshes that use it drawn on top.  Use it to fit a mesh to its art and to place art on its atlas page.

.. toctree::
	:maxdepth: 1

	texture_selector
	placement
	editing

.. figure:: /images/editors/uv_editor.png

	The UV Editor.

What It Shows
=============

The picture is chosen with the texture selector and is one of two things:

* **Page** - A page of the atlas.  By default the editor shows the page of the drawable you are working on.
* **Source layer** - The artwork of the drawable as it was before it was packed into the atlas.

The meshes are drawn over the picture as **islands**, the outlines of their triangles.

Navigation works the same as in the 2D Viewport.  Each area keeps a separate view for every page and layer.  The grid is in texels.  See :doc:`/editors/viewport_2d/navigation` and :doc:`/editors/viewport_2d/overlays`.

The selection is shared with the other editors, so a vertex or drawable selected here is also selected in the 2D Viewport and the Outliner.

Header Controls
===============

From left to right the header has:

Texture selector
	Chooses the picture: :guilabel:`Follow Selection`, :guilabel:`Source Layer`, or a page.  See :doc:`/editors/uv_editor/texture_selector`.

:guilabel:`Find by Artwork`
	Finds a drawable by the artwork layer it uses.  Only shown when the puppet has source artwork.

Select mode buttons
	Vertex, edge, and face select mode.  Only shown in Edit Mode.

:guilabel:`Pivot Point`
	The pivot for rotating and scaling.  See :doc:`/interface/pie_menus`.

:guilabel:`Snap`
	The UV snap menu, also available as the pie on :kbd:`Shift-S`.  See :doc:`/editors/uv_editor/editing`.

Proportional editing
	The toggle, the falloff, and the :guilabel:`Proportional Size` in texels.  Only shown in Edit Mode.  See :doc:`/modelling/proportional_editing`.

:guilabel:`Show Overlays` and :guilabel:`Viewport Overlays`
	The overlays of the area.  See :doc:`/editors/viewport_2d/overlays`.

The select mode, pivot point, and proportional editing toggle are shared with the 2D Viewport.  The picture, the proportional size, and the overlays are per area.

Object Mode and Edit Mode
=========================

In **Object Mode** the islands of every visible mesh on the picture are drawn, and each is a click target for its drawable.  With a page shown, the art can be moved, turned, scaled, and pinned.  See :doc:`/editors/uv_editor/placement`.

In **Edit Mode** only the meshes that you are editing are drawn, with their vertices, edges, and faces, because those are the ones whose coordinates can move.  You select elements and transform them.  See :doc:`/editors/uv_editor/editing`.

In **Pose Mode** the editor is view-only, because posing has nothing to do with the texture.  You can change the picture and navigate, and nothing else.

A mesh that is hidden is neither drawn nor picked in Object Mode.  A mesh without texture coordinates is never shown.

Context Menu
============

Right-click on the picture to open the context menu:

* :guilabel:`Mirror X` and :guilabel:`Mirror Y`, which are dimmed outside Edit Mode.
* :guilabel:`Generate Mesh from Art` and :guilabel:`Generate Quad Mesh`, in either mode, each dimmed when its command is not available.  They show their shortcut when they have one.

The right-click menu of the area itself, with the layout commands, is on the header.  See :doc:`/interface/window_system` and :doc:`/modelling/generate_mesh`.

Sidebar
=======

:kbd:`N` toggles the sidebar.  The :guilabel:`Item` tab shows the selected texture coordinates in Edit Mode and the placement of the art in Object Mode.  The :guilabel:`View` tab has the UV cursor.  See :doc:`/editors/viewport_2d/sidebar`.

.. seealso::

	* :doc:`/editors/uv_editor/texture_selector`
	* :doc:`/editors/uv_editor/placement`
	* :doc:`/editors/uv_editor/editing`
	* :doc:`/artwork/atlas_packing`
