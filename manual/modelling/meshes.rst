******
Meshes
******

A mesh is the shape that the art of a drawable is drawn on.  Editing a mesh sets where the art bends and how finely.  Most meshes are generated from the art first and then edited by hand.  See :doc:`/modelling/generate_mesh` for generating them.

What a Drawable Mesh Is
=======================

A mesh is a set of **vertices** joined into **triangles**.  Meshes only have triangles: There are no quads or larger(n-gon) faces.  Each vertex has:

* **Position** - Where the vertex is at rest.
* **Texture coordinate** - The point of the art that the vertex shows.  Moving a vertex in the viewport keeps its texture coordinate, so the art stretches.  Moving the texture coordinate in the UV Editor does the opposite.  See :doc:`/editors/uv_editor/editing`.
* **Keyed motion** - How the vertex moves at each key of a keyed mesh and in each blend shape.  The mesh that is drawn is the rest position with the motion of the current pose applied.

A drawable can have no mesh.  It then has nothing to select or edit and is skipped by transforms.  The Data tab of the Properties editor shows ``No mesh`` or the number of vertices and triangles, which the status bar also shows as ``Verts`` and ``Tris``.  See :doc:`/editors/properties/data_tab`.

The **topology** of a mesh is how its vertices are joined.  Moving vertices keeps the topology.  The operations on this page change it by adding, removing, or joining vertices.  The motion at every key and in every blend shape is carried along with each vertex, so editing a mesh does not undo a rig that is already keyed.

The mesh being edited is always drawn over the art.  The :guilabel:`Wireframe` overlay also draws the meshes of the other drawables.  See :doc:`/editors/viewport_2d/overlays`.

Mesh Editing Operators
======================

Select the elements in Edit Mode, in the select mode that the operation needs, and run it.  Each operation is one undo step and leaves its result selected.

Duplicate
---------

.. admonition:: Reference
	:class: refbox

	:Mode: Object Mode, Edit Mode
	:Menu: Context menu
	:Shortcut: :kbd:`Shift-D`

In **Edit Mode** it copies the selected elements within the same mesh.  The copies are selected and a Grab starts on them if the pointer is over a viewport.  The Grab does not use proportional editing, which would also move the originals.

Because meshes only have triangles, a copy is made of every selected vertex and every triangle whose three corners are all selected.  An edge that is not a side of a selected triangle is not copied, so two selected neighbors become two points that are not joined.  Select the triangles to copy them whole.

In **Object Mode** it copies whole objects: every selected drawable that has a mesh and every selected warp deformer.  Parts and rotation deformers are not copied.

* The copy has the name and ID of the original with a number added, such as ``.001`` or ``.002``.
* It is placed directly after the original in the Outliner, in the same part and under the same parent deformer.
* It has the keyforms and blend shapes of the original.  They are shared until one of the two is edited, and then only that one changes.
* It draws the same art as the original from the same place on the atlas.  See :doc:`/modelling/parts_and_drawables`.
* It is not glued to anything.
* If a warp deformer and a drawable inside it are both selected, the copy of the drawable is placed inside the copy of the warp.

The copies are selected and a Grab starts on them if the pointer is over a viewport.  The copy and the Grab are separate undo steps.

Merge Vertices
--------------

.. admonition:: Reference
	:class: refbox

	:Mode: Edit Mode
	:Menu: Context menu
	:Shortcut: :kbd:`M`

Merges the selected vertices into one.  :kbd:`M` opens the Merge pie, and the context menu has the same three choices as a submenu.

.. list-table::
	:header-rows: 1

	* - Choice
	  - Position of the merged vertex
	* - :guilabel:`Merge at Center`
	  - The center of the selected vertices.  Its keyed motion and texture coordinate are the average of theirs.
	* - :guilabel:`Merge at First`
	  - The first selected vertex, which is not changed.
	* - :guilabel:`Merge at Last`
	  - The last selected vertex, which is not changed.

Triangles that had two of the merged vertices as corners are removed.  Afterwards the operation strip has a :guilabel:`Merge At` row with the choices Center, First, and Last.  See :doc:`/interface/operation_strip` and :doc:`/interface/pie_menus`.

Merge needs two or more selected vertices in vertex select mode.

Connect Vertices
----------------

.. admonition:: Reference
	:class: refbox

	:Mode: Edit Mode
	:Menu: Context menu
	:Shortcut: :kbd:`J`

Cuts a line between two selected vertices.  Every edge that the line crosses is split where it crosses, and the triangles along the line are divided so that the line becomes edges.  The new edges are selected.

Connect needs exactly two selected vertices in vertex select mode.  Nothing is changed if the two vertices are already joined by an edge, if the line crosses nothing, or if the crossing is one that the cut cannot handle.  A notice is shown instead.

.. video:: /images/modelling/connect.mp4
	:caption: Connect Vertices cuts a line between two vertices.
	:autoplay:
	:loop:
	:muted:

Rip
---

.. admonition:: Reference
	:class: refbox

	:Mode: Edit Mode
	:Command palette: :guilabel:`Rip`
	:Shortcut: :kbd:`V`

Tears the mesh open at the selected vertices.  A vertex where several triangles meet is split in two, and the triangles on the side of the pointer are moved to the copy.  A Grab without proportional editing starts immediately, and moving the copy away opens a seam.

Rip depends on the position of the pointer, so it is run with its shortcut over the viewport and is not in the context menu.  It is not available in face select mode.  A notice is shown if a selected vertex is not between triangles that can be separated.

The Viewport Context Menu
=========================

Right-click in the viewport to open a menu of commands for the current mode.  In Edit Mode it has :guilabel:`Merge Vertices` as a submenu, :guilabel:`Connect Vertices`, :guilabel:`Duplicate`, :guilabel:`Select All`, :guilabel:`Invert Selection`, :guilabel:`Select Linked`, :guilabel:`Snap`, :guilabel:`Generate Mesh from Art`, :guilabel:`Generate Quad Mesh`, :guilabel:`Subdivide Lattice`, and :guilabel:`Frame Selected`.  Entries that cannot be used are greyed out.  See :doc:`/editors/viewport_2d/index`.

Rip and Vertex Slide are not in the menu because they depend on the position of the pointer.  Use their shortcuts or the command palette.

Lattices Are Meshes Too
=======================

The lattice of a warp deformer is edited in Edit Mode with the same tools as a mesh: The select modes, box and circle select, Grab, Rotate, and Scale, proportional editing, and snapping.  Its points are its vertices and its cells form a grid.  See :doc:`/rigging/deformers`.

The difference is that the topology of a lattice is fixed.  Its points can be moved, but not added, merged, or connected, so Merge, Connect, Rip, and Duplicate show a notice on a lattice and change nothing.  To change the number of rows and columns, use the :guilabel:`Rows` and :guilabel:`Columns` fields of the Data tab or :guilabel:`Subdivide Lattice`.

Current Limitations
===================

* Meshes only have triangles.  No operation makes a quad, and a selected face is always a triangle.
* There are no commands to delete selected vertices or faces.  To remove part of a mesh, generate the mesh again with different settings.
* Vertex Slide, Rip, and the Grab that follows a Duplicate need the pointer over the viewport.
* Meshes are edited at rest.  Pose Mode shapes the lattices of warp deformers, but not the vertices of a mesh.

.. seealso::

	* :doc:`/modelling/selecting`
	* :doc:`/modelling/transforming`
	* :doc:`/modelling/generate_mesh`
	* :doc:`/rigging/deformers`
	* :doc:`/editors/uv_editor/editing`
	* :doc:`/troubleshooting/common_messages`
