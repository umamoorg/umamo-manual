*******
Editors
*******

An editor is what an area of the window shows.  Umamo has ten editors and any area can be switched to any of them.  See :doc:`/interface/window_system` for how areas are split and joined and :doc:`/interface/workspaces` for the layouts that come with Umamo.

.. toctree::
	:maxdepth: 1

	viewport_2d/index
	outliner
	properties/index
	parameters
	keyform_sheet
	uv_editor/index
	sources
	tool_settings
	history
	logs

Areas and Editor Types
======================

The dropdown at the left end of an area's header switches it to another editor.  The same editor can be open in several areas at once, each with its own view.

.. list-table::
	:header-rows: 1

	* - To
	  - Use
	* - Select, move, and shape the model and key a pose
	  - :doc:`/editors/viewport_2d/index`
	* - Find, hide, rename, or reparent an object
	  - :doc:`/editors/outliner`
	* - Type an exact value, set a parent, or choose a blend mode
	  - :doc:`/editors/properties/index`
	* - Pose the model and manage the parameters
	  - :doc:`/editors/parameters`
	* - See, select, and move the keys of a parameter
	  - :doc:`/editors/keyform_sheet`
	* - Fit a mesh to its texture and place art on its atlas page
	  - :doc:`/editors/uv_editor/index`
	* - See which artwork files the model came from and repair a broken link
	  - :doc:`/editors/sources`
	* - Browse the undo steps and go back to one
	  - :doc:`/editors/history`
	* - Read the application log
	  - :doc:`/editors/logs`
	* - Set the options of the tool in use
	  - :doc:`/editors/tool_settings`, which is not available yet.

All editors show the same model and share the same selection.  Selecting something in one selects it in the others.

The Area Header
===============

Every area has a header with the editor type at its left end followed by the controls of that editor.  Most headers follow the same plan:

* Controls that create or change something come first, such as :guilabel:`Add Parameter` and :guilabel:`Import Artwork…`.
* The search field is in the middle.
* Filters and view controls are at the right end.

The 2D Viewport and the UV Editor share the select mode, pivot point, and proportional editing settings, so changing one in a viewport changes it in the UV Editor too.

Most controls are hidden until a puppet is open.  When a header is too narrow, the controls that do not fit move into an overflow menu at its end.  Right-clicking the header opens the area menu with the layout commands.  See :doc:`/interface/window_system`.

Default Workspaces
==================

Umamo opens in the Modelling workspace.

.. list-table::
	:header-rows: 1

	* - Workspace
	  - Editors
	* - Modelling
	  - :doc:`/editors/parameters` on the left, :doc:`/editors/viewport_2d/index` in the middle above the :doc:`/editors/keyform_sheet`, and the :doc:`/editors/outliner` above :doc:`/editors/properties/index` on the right
	* - Texture
	  - Two :doc:`/editors/uv_editor/index` on the left, the 2D Viewport in the middle, and a column of :doc:`/editors/sources`, the Outliner, and Properties on the right
	* - Physics
	  - A single 2D Viewport.  The physics tools are not available yet.

:doc:`/editors/history` and :doc:`/editors/logs` are not in any default workspace.  Switch an area to them when needed.  See :doc:`/interface/workspaces`.

View State Saved with the Puppet File
=====================================

Each area's editor state is saved into the puppet file, so the file reopens with the editors as you left them.  See :doc:`/files/uma`.

.. list-table::
	:header-rows: 1

	* - Editor
	  - What is saved
	* - 2D Viewport
	  - The pan and zoom, the overlays, the toolbar, and the sidebar
	* - UV Editor
	  - The picture it shows, the overlays, and the sidebar
	* - Outliner
	  - The open branches, the row filters, and the shown columns
	* - Properties
	  - The tab, the folded sections, and the height of the Masked By list
	* - Parameters
	  - The open groups, the open range editors, and the selection filter
	* - Keyform Sheet
	  - The open owners, the folded parameters, the filters, the visible part of the range, and the width of the names
	* - Sources
	  - The open rows and the row filters

Search text and the proportional size of the UV Editor are not saved.

Commands Act on the Area Under the Pointer
==========================================

Shortcuts and command palette commands go to the area under the pointer, so the same key can do different things in each editor:

* :kbd:`Home` frames the model in a viewport, the page in a UV Editor, and the keys in a Keyform Sheet.
* :kbd:`B` starts a box select in a viewport, a UV Editor in Edit Mode, and a Keyform Sheet.
* :kbd:`I` inserts a key on a track in the Keyform Sheet or on a field in the Properties editor.
* :kbd:`N` toggles the sidebar of a viewport or UV Editor.
* :kbd:`P` and :kbd:`Alt-P` pin and unpin art in a UV Editor only.

Commands that belong to one editor do nothing over another.  See :doc:`/interface/command_palette` and :doc:`/interface/keymap`.

Search Fields and Filter Popups
===============================

Search fields and filter popups work the same way in every editor that has them:

* A search matches part of a name, ignoring case.  The Parameters editor also matches parameter IDs and the Properties editor matches field labels.
* While searching, every branch, group, and section is held open.
* A filter button opens a popup of checkboxes that stays open while you change them.  The button's icon changes while a filter is on.

.. seealso::

	* :doc:`/interface/window_system`
	* :doc:`/interface/workspaces`
	* :doc:`/interface/keymap`
