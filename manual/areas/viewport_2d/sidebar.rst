*******
Sidebar
*******

The sidebar is a set of sections at the right edge of a 2D Viewport or UV Editor.  It shows exact values for the selection, the active tool, and the cursor.

Opening and Resizing
====================

The sidebar is open by default.

* Click the **pull tab** at the top of the right edge of the area or press :kbd:`N` to open and close it.
* Drag the **inner edge** to resize it between 160 and 480 pixels.  Dragging it narrower than the minimum closes it.

The open state, width, current tab, and folded sections are saved per area into the puppet file.  :guilabel:`Sidebar`, under :guilabel:`Show by Default` in Settings, sets whether new areas show it.  See :doc:`/interface/settings`.

.. figure:: /images/areas/viewport_sidebar.png

	The sidebar of the 2D Viewport.

Tabs and Sections
=================

The sidebar has three tabs: :guilabel:`Item`, :guilabel:`Tool`, and :guilabel:`View`.

Item Tab
--------

The :guilabel:`Transform` section shows values for the selection:

* **Object Mode** - The position and size of the active object.  These are the same fields as in the Properties area.  See :doc:`/areas/properties/object_tab`.
* **Edit Mode** and **Pose Mode** - The X and Z position of the selected vertex or lattice point, or the median of several.  Positions are in pixels from the world axes.  Typing a value moves the selection.  For lattice points there is also a :guilabel:`Depth` field: how far behind the art the points are, in pixels, or the mean of several.  A negative depth is in front of the art.  See :doc:`/rigging/depth_rotation`.

Tool Tab
--------

The :guilabel:`Active Tool` section names the tool or transform that is active in the area, such as ``Grab`` or ``Box Select``.  Tool settings are not available here yet.  See :doc:`/areas/tool_settings` and :doc:`/interface/operation_strip`.

View Tab
--------

The :guilabel:`2D Cursor` section has the :guilabel:`X` and :guilabel:`Z` position of the cursor from the world axes.  Changing a value places the cursor.  Moving the cursor is not recorded in the undo history.

Folding Sections and Switching Tabs
===================================

* Click the heading of a section to fold or unfold it.
* Click a tab to show it or use :kbd:`Ctrl`-wheel over the tabs to step through them.
* :guilabel:`Next Sidebar Tab` and :guilabel:`Previous Sidebar Tab` are in the command palette.  They have no default shortcut.  See :doc:`/interface/keymap`.

UV Editor Sections
==================

The sidebar of the UV Editor has the same three tabs:

:guilabel:`Item` in Edit Mode
	The X and Y of the selected texture coordinates, or their median, in pixels from the top left of the shown page or artwork.

:guilabel:`Item` in Object Mode
	The placement of the art on its page: :guilabel:`X` and :guilabel:`Y` in pixels from the top left of the page, :guilabel:`Angle`, :guilabel:`Scale X`, and :guilabel:`Scale Y`.  A negative scale mirrors the art.  The fields are disabled when the art cannot be moved, such as when its tile is pinned.  See :doc:`/areas/uv_editor/placement`.

:guilabel:`Tool`
	The same :guilabel:`Active Tool` section.

:guilabel:`View`
	The X and Y of the UV cursor in pixels.

.. seealso::

	* :doc:`/areas/properties/object_tab`
	* :doc:`/areas/uv_editor/placement`
	* :doc:`/interface/settings`
