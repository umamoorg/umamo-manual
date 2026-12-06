*******
Physics
*******

.. admonition:: Not yet available
	:class: caution

	This feature is not available in Umamo yet.  This page records its current status.

Physics is a simulation that moves parameters automatically in response to the movement of the head and the body, such as hair that sways or a skirt that swings.  Cubism has an editor for it and a file for its settings.  Umamo does not edit or play physics yet, but it preserves the physics of an imported model.

Current Status
==============

* There is no physics editor.  The :guilabel:`Physics` workspace is a single 2D Viewport that is reserved for the physics tools.  See :doc:`/interface/workspaces`.
* Physics is not simulated.  The viewport shows the pose set by the parameters, so a model that swayed in Cubism stays still until its parameters are moved.
* Physics settings cannot be created, changed, or viewed.
* Motions and expressions cannot be edited or played either.  Animation is a long-term goal of the project.  See :doc:`/about/introduction`.

What Is Preserved
=================

The physics of an imported model is preserved in these ways:

* **MOC3** - The physics file of the model (``.physics3.json``) is read on import, and :guilabel:`Export MOC3` writes it back unchanged.  The :guilabel:`Physics settings (physics3.json)` option is unchecked and greyed out when the model has none.  See :doc:`/files/exporting`.
* **CMO3** - The physics settings inside a CMO3 are kept while the puppet is open, and :guilabel:`Export CMO3` writes them back.  They are not saved into an UMA file, so a CMO3 that is exported after the UMA file is closed and reopened has no physics.  A notice says so on the first save.  Keep the CMO3 or the MOC3 that the puppet came from.  See :doc:`/files/uma`.
* **UMA** - An UMA file does not store physics, motions, or expressions.

These files refer to parameters by their IDs.  If a parameter is deleted, or its ID is shortened by an export, the physics file still refers to the old ID.  Umamo does not change the file.  The export report lists the settings that refer to a missing parameter so that they can be fixed in the Cubism Editor.  See :doc:`/files/export_notices`.

Planned
=======

A physics interface is planned before animation.  There is no date for it.  See :doc:`/about/introduction`.

.. seealso::

	* :doc:`/interface/workspaces`
	* :doc:`/files/uma`
	* :doc:`/files/exporting`
