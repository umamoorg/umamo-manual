********
Settings
********

The Settings window holds the settings that belong to the editor and not to a specific puppet file: The language and the theme, how the viewport draws, how artwork is ingested, and your shortcuts.  Settings are also called Preferences in other applications.

Opening Settings
================

Choose :menuselection:`Edit --> Settings…`, or press :kbd:`Ctrl-Comma`.  It is in the command palette as :guilabel:`Settings`.

The window opens over the Umamo window.  The categories are in a list on the left and the settings of the chosen one are on the right, grouped into cards.  Click the heading of a card to fold or unfold it.  Umamo remembers which cards are folded in its settings.  Hover the pointer over the label of a setting to read a description of it.

.. figure:: /images/interface/settings_window.webp

	The Settings window.

There is no :guilabel:`Okay` or :guilabel:`Apply`: every change takes effect and is saved as you make it, so the language, the theme, and the colors change behind the window while you work in it.  Close it with the button at its top right, with :kbd:`Escape`, or by clicking outside it.

The settings are saved in a file in your user folder.  See :doc:`/getting_started/configuration`.  Nothing in this window changes a puppet file.

Interface
=========

Display
-------

.. list-table::
	:header-rows: 1

	* - Setting
	  - Default
	  - What it does
	* - :guilabel:`Theme`
	  - Dark
	  - The color scheme of the interface: :guilabel:`Dark`, :guilabel:`Light`, or :guilabel:`System`, which follows your operating system.
	* - :guilabel:`Language`
	  - From your system
	  - The language of the menus, areas, and messages.  Umamo picks one at the first start from your system's languages.  See :doc:`/about/contribute/translations`.

Editing
-------

.. list-table::
	:header-rows: 1

	* - Setting
	  - Default
	  - What it does
	* - :guilabel:`History Steps`
	  - 200
	  - How many undo steps are kept, from 1 to 1000.  More steps use more memory.  Lowering it trims the history of the open puppet file, but never the current step or the steps you can redo.  See :doc:`/areas/history`.
	* - :guilabel:`Repeating Parameter Control`
	  - Dial
	  - The control that the Parameters area shows for a repeating parameter: :guilabel:`Dial` for a circular dial, or :guilabel:`Slider and Pad` for the slider and 2D pad that other parameters have.  A parameter can override it from its context menu.  See :doc:`/areas/parameters`.

Updates
-------

.. list-table::
	:header-rows: 1

	* - Setting
	  - Default
	  - What it does
	* - :guilabel:`At Startup`, under :guilabel:`Check for Updates`
	  - On
	  - Whether Umamo checks once a day if a newer version is out.  See :doc:`/getting_started/updating`.

Colors
======

The colors that Umamo draws over your art.  They are your colors and not a part of the theme because no theme can know what reads well against a piece of art.  Each is a hexadecimal color written ``#AARRGGBB``: the opacity, then red, green, and blue.  An edit recolors the viewport as you type.

Viewport
--------

.. list-table::
	:header-rows: 1

	* - Setting
	  - Default
	  - Used for
	* - :guilabel:`Selection Highlight`
	  - ``#FF338CFF``
	  - The tint over the drawables that are selected.
	* - :guilabel:`Active Selection Highlight`
	  - ``#FF7DE400``
	  - The same, for the active drawable.
	* - :guilabel:`Warning`
	  - ``#FFFF5A5A``
	  - The outline of a tile that overlaps a neighbor or spills off its atlas page.
	* - :guilabel:`Pinned Placement`
	  - ``#FFB266FF``
	  - The mesh edges of a tile that is pinned to its place on an atlas page in the UV Editor.

Mesh Editing
------------

The elements of a mesh in Edit Mode, in three groups that fold on their own: :guilabel:`Vertex`, :guilabel:`Edge`, and :guilabel:`Face`.  Each has three colors:

:guilabel:`Idle`
	An element that is not selected.

:guilabel:`Selected`
	An element that is selected.

:guilabel:`Active`
	The element you selected last.

Deformers
---------

The lattice of a warp deformer, by role: :guilabel:`Idle`, :guilabel:`Selected`, :guilabel:`Active`, :guilabel:`Unkeyed` for a lattice that has been posed, but not keyed yet, and :guilabel:`Hovered` for the lattice under the pointer.  The selected and active colors start the same as the selection highlights, so a selected warp reads as selected art does.

Viewport
========

For the performance settings, see :doc:`/troubleshooting/performance_and_memory`.

Navigation
----------

.. list-table::
	:header-rows: 1

	* - Setting
	  - Default
	  - What it does
	* - :guilabel:`Zoom Step`
	  - 1
	  - How far each notch of the mouse wheel zooms, from 0.1 to 100 percent.
	* - :guilabel:`Coarse Zoom Step`
	  - 5
	  - The same, while :kbd:`Shift` is held, and for the larger zoom commands.

Grids
-----

.. list-table::
	:header-rows: 1

	* - Setting
	  - Default
	  - What it does
	* - :guilabel:`Grid Scale`
	  - 100
	  - The distance between the major lines of the grid in the 2D Viewport, in world units, from 1 to 100000.
	* - :guilabel:`Grid Subdivisions`
	  - 10
	  - How many cells each major cell of that grid is divided into, from 1 to 100.
	* - :guilabel:`UV Grid Scale`
	  - 256
	  - The same, for the grid of the UV Editor, in texels.
	* - :guilabel:`UV Grid Subdivisions`
	  - 8
	  - The same, for the UV Editor's cells.

The grid can also be set for one area in its overlays.  See :doc:`/areas/viewport_2d/overlays`.

Quality
-------

Both checkboxes are under the :guilabel:`Supersampling` heading.

.. list-table::
	:header-rows: 1

	* - Setting
	  - Default
	  - What it does
	* - :guilabel:`2x Render Quality`
	  - On
	  - Renders the viewports at twice the resolution and then scales them down to create clean looking edges.  Turn this off on slow computers to increase performance.
	* - :guilabel:`Continue While Resizing`
	  - On
	  - Keeps that quality while you resize the window or drag a splitter.  Only available with :guilabel:`2x Render Quality` on.

Display
-------

Both checkboxes are under the :guilabel:`Show by Default` heading.

.. list-table::
	:header-rows: 1

	* - Setting
	  - Default
	  - What it does
	* - :guilabel:`Toolbar`
	  - On
	  - Whether a viewport shows its toolbar until you hide it there.
	* - :guilabel:`Sidebar`
	  - On
	  - The same, for the sidebar.

An area that you have toggled keeps its own choice, so changing the default does not flip it.

Import
======

How artwork is brought into a puppet file.  See :doc:`/artwork/importing`.

New Models
----------

.. list-table::
	:header-rows: 1

	* - Setting
	  - Default
	  - What it does
	* - :guilabel:`Parameter Template`
	  - Humanoid
	  - The parameters that a puppet made from imported artwork starts with: :guilabel:`Humanoid` for the usual set, or :guilabel:`None`.

Meshes
------

.. list-table::
	:header-rows: 1

	* - Setting
	  - Default
	  - What it does
	* - :guilabel:`Initial Mesh`
	  - Generate Mesh from Art
	  - The mesh that each new layer starts with: :guilabel:`Generate Mesh from Art`, or a plain :guilabel:`Quad` of two triangles.
	* - :guilabel:`Mesh Generation Preset`
	  - Standard
	  - The preset for generated meshes: :guilabel:`Standard`, :guilabel:`Fine`, or :guilabel:`Coarse`.  See :doc:`/modelling/generate_mesh`.

Artwork Files
-------------

.. list-table::
	:header-rows: 1

	* - Setting
	  - Default
	  - What it does
	* - :guilabel:`Align Added Artwork`
	  - Center
	  - Where a file that is added later sits on the canvas, among the nine places from :guilabel:`Top Left` to :guilabel:`Bottom Right`.  It sets the :guilabel:`Align` row of the import's operation strip.
	* - :guilabel:`Watched Artwork Files`
	  - Reload Automatically
	  - What Umamo does when an artwork file changes on disk: :guilabel:`Reload Automatically`, :guilabel:`Notify Only`, or :guilabel:`Off`.  It applies at once.  See :doc:`/artwork/source_watcher`.

Sources
-------

.. list-table::
	:header-rows: 1

	* - Setting
	  - Default
	  - What it does
	* - :guilabel:`Also Mark Layer as Ignored`, under :guilabel:`Deleting Art`
	  - Off
	  - When deleting artwork from the Sources area, also mark the artwork layer as ignored.  This will prevent the layer from returning when reloading the artwork.
	* - :guilabel:`Measure From World Axes`, under :guilabel:`Layer Positions`
	  - Off
	  - In the Sources area, measure layer positions from the world axes instead of the artwork's top left corner.

Keybindings
===========

The preset, a search field, and every command with its shortcuts, in categories that fold.  A command can have several shortcuts.  See :doc:`/interface/keymap`.

Pen
===

The category is empty for now.  It only says ``Pen configuration is coming soon.``  See :doc:`/interface/pen_and_touch`.

.. seealso::

	* :doc:`/interface/keymap`
	* :doc:`/getting_started/configuration`
	* :doc:`/artwork/importing`
	* :doc:`/artwork/source_watcher`
	* :doc:`/areas/viewport_2d/overlays`
