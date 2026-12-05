*******
History
*******

The History editor lists the undo steps of the open puppet in order.  Click any step to go back or forward to it.

The history is not saved into the puppet file.  A puppet file that you open starts with a single step.

.. admonition:: Screenshot needed
	:class: screenshot-needed

	:Show: The History editor with about ten steps, the current step highlighted in the middle of the list, the steps after it dimmed, and the dot that marks the saved step on one of the rows.
	:Setup: Open a model, make a few edits, save, make a few more, and then undo twice.
	:Crop: The History area only.
	:Save as: ``images/editors/history.png``
	:Caption: The History editor.

Reading the List
================

The oldest step is at the top.  The first step, ``Open``, is the puppet as it was when opened.  Each step after it is named for the operation, such as ``Move Vertices`` or ``Insert Keyframe``.  See `Step Label Reference`_.

* **Current step** - The highlighted row.
* **Undone steps** - The dimmed rows below the current step.  They can be redone.
* **Saved step** - Marked with a dot at the right end of the row.  The window title shows a ``*`` when you are at any other step.

Making a change while at an earlier step discards the undone steps.

Jumping to a Step
=================

Click a row to go to that step.  The puppet, the selection, and the mode are restored to what they were at that step.  Click a dimmed row to go forward again.

Jumping to a step closes the operation strip.  See :doc:`/interface/operation_strip`.

Undo and Redo
=============

Undo
----

.. admonition:: Reference
	:class: refbox

	:Menu: :menuselection:`Edit --> Undo`
	:Shortcut: :kbd:`Ctrl-Z`

Goes back one step.

Redo
----

.. admonition:: Reference
	:class: refbox

	:Menu: :menuselection:`Edit --> Redo`
	:Shortcut: :kbd:`Ctrl-Shift-Z`

Goes forward one step.  The Cubism keymap also binds :kbd:`Ctrl-Y`.

History Steps Setting
=====================

The number of steps that are kept is set by :guilabel:`History Steps` in the :guilabel:`Interface` category of :menuselection:`Edit --> Settings…`.  The default is 200 and it can be from 1 to 1000.  The oldest steps are dropped once the limit is reached.

Lowering the limit trims the history of the open puppet immediately, but never removes the current step or the steps that can be redone.  Steps use memory, so a lower limit can help with very large puppets.  See :doc:`/interface/settings` and :doc:`/troubleshooting/performance_and_memory`.

Step Label Reference
====================

The label of a step is the name of its operation, the same name that the operation strip uses as its title.

.. list-table::
	:header-rows: 1

	* - Group
	  - Labels
	* - Opening, selecting, and modes
	  - Open, Select, Change Mode, Select Elements, Change Select Mode, Select Parameter, Select Keyframe
	* - Parts
	  - Toggle Part Visibility, Rename Part, Toggle Part Selectability, Move Part, Delete Part, Toggle Guide Image, Set Part Draw Order, Set Group Mode, Set Composite
	* - Drawables
	  - Toggle Mesh Visibility, Rename Mesh, Toggle Mesh Selectability, Move Mesh, Delete Mesh, Duplicate Drawable, Set Blend Mode, Set Alpha Mode, Toggle Back-Face Culling, Toggle Invert Mask, Set Parent Deformer, Set Masks, Set Multiply Color, Set Screen Color, Set Opacity, Set Draw Order
	* - Deformers
	  - Rename Deformer, Toggle Deformer Selectability, Move Deformer, Delete Deformer, Create Warp Deformer, Set Deformer Opacity, Set Deformer Multiply Color, Set Deformer Screen Color, Set Flip X, Set Flip Y, Set Part, Set Base Angle, Toggle Bilinear Warp
	* - Parameters
	  - Adjust Parameter, Edit Parameter Range, Link Parameters, Unlink Parameters, Move Parameter, Add Parameter, Rename Parameter, Delete Parameter, Create Group, Rename Group, Delete Group
	* - Keys
	  - Insert Keyframe, Move Keyframe, Remove Keyframe
	* - Mesh editing
	  - Move Vertices, Scale Vertices, Rotate Vertices, Slide Vertex, Duplicate, Merge Vertices, Rip, Connect Vertices, Generate Mesh from Art, Generate Quad Mesh
	* - Lattices
	  - Move Lattice Points, Scale Lattice Points, Rotate Lattice Points, Slide Lattice Point, Lattice Resolution, Subdivide Lattice
	* - Pose Mode
	  - Pose: Move Lattice Points, Pose: Scale Lattice Points, Pose: Rotate Lattice Points, Pose: Slide Lattice Point, Clear Pose Edits
	* - Objects
	  - Move Objects, Scale Objects, Rotate Objects, Duplicate Objects
	* - UVs
	  - Move UVs, Scale UVs, Rotate UVs, Mirror UVs
	* - The puppet
	  - Set Canvas Size, Set World Origin, Change Texture Display, Set Runtime Target
	* - The atlas
	  - Move Art On Atlas, Rotate Art On Atlas, Scale Art On Atlas, Pin Art On Atlas, Unpin Art On Atlas, Repack Atlas
	* - Artwork
	  - Import Artwork, Reload Artwork, Relink Art, Match Artwork, Replace Artwork, Unbind Art, Delete Art, ``Delete Art, Ignore Layer``, Ignore Layer, Stop Ignoring Layer

A step with a name that is not in this list is shown as ``Edit``.

.. seealso::

	* :doc:`/interface/menus`
	* :doc:`/interface/settings`
	* :doc:`/interface/operation_strip`
