*******
Artwork
*******

A Umamo model starts as artwork.  Importing a layered file creates a drawable with a mesh for each layer and a texture atlas that holds the art.  This chapter covers how artwork gets into a puppet, how it is kept up to date while the artwork changes, and how it is packed into the atlas.

.. toctree::
	:maxdepth: 1

	supported_formats
	importing
	relinking_and_reloading
	source_watcher
	atlas_packing

The Source-Art Workflow
=======================

#. **Import the artwork** - Use :menuselection:`File --> Import --> Artwork…` on a new puppet.  Each layer becomes a drawable and each folder becomes a part.  See :doc:`/artwork/importing`.
#. **Rig the model** - Edit the meshes, build deformers, and key the parameters.  See :doc:`/rigging/index`.
#. **Keep painting** - When the artwork file is saved again, Umamo either reloads it automatically or notifies you.  See :doc:`/artwork/source_watcher`.
#. **Reload and relink** - Changed layers are updated in place, new layers are added, and layers that cannot be matched are marked for review.  Rig work is never discarded by a reload.  See :doc:`/artwork/relinking_and_reloading`.
#. **Pack the atlas** - The art is arranged on texture pages on import and again whenever you repack.  See :doc:`/artwork/atlas_packing`.
#. **Export** - See :doc:`/files/exporting`.

The artwork files themselves are not stored in the puppet file.  It stores their paths and a copy of the pixels of every piece of art.  See :doc:`/files/uma`.

.. admonition:: Screenshot needed
	:class: screenshot-needed

	:Show: The Texture workspace with a model made from artwork: the UV Editor showing an atlas page, the 2D Viewport, and the column of the Sources editor with a file open to its layers, the Outliner, and the Properties editor.
	:Setup: Add a layered file with several folders to a new document, switch to the Texture workspace, and select a drawable.
	:Crop: The whole window.
	:Save as: ``images/artwork/workflow.png``
	:Caption: A model made from artwork, in the Texture workspace.

Which Editors Are Involved
==========================

:doc:`/editors/sources`
	Lists the files, layers, tiles, and drawables.  This is where artwork is imported, reloaded, matched, and relinked.

:doc:`/editors/uv_editor/index`
	Shows the atlas pages and source layers.  Art can be placed and pinned on a page here.

:doc:`/editors/properties/document_tab`
	Has the :guilabel:`Show source artwork` setting, which chooses whether the viewports draw the model from the source layers or from the atlas pages.

:doc:`/interface/operation_strip`
	Shows the settings of an import, reload, match, or repack after it has run.

:doc:`/interface/settings`
	The :guilabel:`Import` category has the parameter template, the initial mesh, the alignment of added files, and the watch mode.

Puppets That Can Take Artwork
=============================

Whether artwork can be added depends on where the puppet came from:

.. list-table::
	:header-rows: 1

	* - Puppet
	  - Artwork
	* - A new puppet
	  - Yes.
	* - A UMA file made from artwork
	  - Yes.  Its artwork files can be reloaded if they are still at their recorded paths.
	* - A CMO3 import
	  - Yes, when all of its drawables are drawn from artwork.  The layers embedded in the CMO3 are used when the artwork files are not found.  See :doc:`/files/cubism_interchange`.
	* - A MOC3 import
	  - No.  Its drawables are drawn from baked texture pages.  Export it as a CMO3, import that file, and add the artwork there.

.. seealso::

	* :doc:`/editors/sources`
	* :doc:`/editors/uv_editor/index`
	* :doc:`/modeling/generate_mesh`
