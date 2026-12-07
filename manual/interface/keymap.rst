******
Keymap
******

The keymap is the list of keyboard shortcuts mapped to commands.  Umamo comes with three presets and you can change any key binding.  Every command is also available from the :guilabel:`Command Palette` or menus if a shortcut is not set.

How Bindings Work
=================

A binding connects a **shortcut** to a **command**.  A shortcut is a key and the modifier keys held down simultaneously: :kbd:`G`, :kbd:`Ctrl-S`, :kbd:`Shift-Alt-Z`.

* **One shortcut runs one command.**  A command can have more than one shortcut, such as the two that open the command palette.
* **A binding names a key by its position.**  The shortcut stays on the same physical key, whatever the layout of your keyboard.  The letters in this manual and in Umamo's menus name keys by their place on a US QWERTY keyboard.
* **The primary modifier changes with the system.**  Where this manual writes :kbd:`Ctrl`, it means :kbd:`Ctrl` on Windows and Linux and :kbd:`Cmd` on MacOS.  MacOS does have one exception to that rule, which is :kbd:`Ctrl-Tab` for Toggle Pose Mode.  This is because :kbd:`Cmd-Tab` belongs to the operating system.
* **Shortcuts act where the pointer is.**  See `Context`_.
* **A text field ignores shortcuts.**  When typing into a text field, such as the search box of the Outliner, the vast majority of shortcuts will be ignored.

The first shortcut of a command is shown at the right end of its menu row, in the command palette, and in the hints on the status bar.

Presets
=======

A preset is a complete keymap to start from.  Choose one in Quick Setup or in the :guilabel:`Keybindings` category of Settings.  See :doc:`/interface/settings`.  Switching presets keeps the changes you have made to single bindings, because they are laid over whichever preset is chosen.

Default
-------

A compact set, similar to Blender.  Tools have a key of their own: :kbd:`G` grabs, :kbd:`R` rotates, :kbd:`S` scales, :kbd:`Tab` toggles Edit Mode, and :kbd:`Ctrl-Tab` toggles Pose Mode.  :kbd:`A` selects all, :kbd:`H` hides, :kbd:`Shift-H` hides everything that is not selected, :kbd:`Alt-H` unhides everything, and :kbd:`1`, :kbd:`2`, and :kbd:`3` change the select mode.  The command palette is on :kbd:`Ctrl-P` and :kbd:`Space`, and zooming is on :kbd:`Ctrl-Equals` and :kbd:`Ctrl-Minus`.

This manual describes the default preset.  :doc:`/appendices/default_shortcuts` lists every binding of the three.

Cubism
------

For people who come from the Cubism Editor and it has fewer keys bound.  We recommend using the default keymap since that is what is used in this manual.  It keeps the shortcuts that work across the application: The file commands, undo and redo with both :kbd:`Ctrl-Shift-Z` and :kbd:`Ctrl-Y`, :kbd:`Ctrl-0` to fit the view, and the keying keys.  The command palette is on :kbd:`Ctrl-P` only, because Cubism uses :kbd:`Space` for panning.  It leaves the single-key tools and :kbd:`Tab` unassigned.  See :doc:`/getting_started/coming_from_cubism`.

Blender
-------

For people who come from Blender.  It is the default preset with Blender's choices where they differ: The command palette is on :kbd:`F3`, :kbd:`Equals` and :kbd:`Minus` zoom without the modifier, and :kbd:`Home` frames everything.

The three differ like this:

.. list-table::
	:header-rows: 1

	* - Command
	  - Default
	  - Cubism
	  - Blender
	* - Command palette
	  - :kbd:`Ctrl-P`, :kbd:`Space`
	  - :kbd:`Ctrl-P`
	  - :kbd:`F3`
	* - Toggle Edit Mode
	  - :kbd:`Tab`
	  - —
	  - :kbd:`Tab`
	* - Redo
	  - :kbd:`Ctrl-Shift-Z`
	  - :kbd:`Ctrl-Shift-Z`, :kbd:`Ctrl-Y`
	  - :kbd:`Ctrl-Shift-Z`
	* - Grab, Rotate, Scale
	  - :kbd:`G`, :kbd:`R`, :kbd:`S`
	  - —
	  - :kbd:`G`, :kbd:`R`, :kbd:`S`
	* - Hide Unselected, Unhide All
	  - :kbd:`Shift-H`, :kbd:`Alt-H`
	  - —
	  - :kbd:`Shift-H`, :kbd:`Alt-H`
	* - Fit View
	  - :kbd:`Ctrl-0`
	  - :kbd:`Ctrl-0`
	  - —
	* - Frame Selected
	  - :kbd:`NumpadDecimal`
	  - :kbd:`Ctrl-Shift-0`
	  - :kbd:`NumpadDecimal`
	* - Zoom In, Zoom Out
	  - :kbd:`Ctrl-Equals`, :kbd:`Ctrl-Minus`
	  - :kbd:`Ctrl-Equals`, :kbd:`Ctrl-Minus`
	  - :kbd:`Equals`, :kbd:`Minus`

Editing Shortcuts
=================

:guilabel:`Keybindings` in Settings lists every command that a shortcut can run.  The :guilabel:`Preset`, the :guilabel:`Reset to Preset` button and a search field are anchored to the top of the window when scrolling.  Under the top area are commands grouped into cards by category and that can have their section cards folded by clicking on its title.  Every command can have multiple bindings so some will have multiple rows for each of its shortcuts.  Any commands without a bound shortcut will read :guilabel:`Unbound`.

.. figure:: /images/interface/keybind_window.webp

	The Keybindings category of Settings.

The categories are :guilabel:`File`, :guilabel:`Artwork`, :guilabel:`Edit`, :guilabel:`Modes`, :guilabel:`Select`, :guilabel:`Transform`, :guilabel:`Snap`, :guilabel:`Mesh`, :guilabel:`Deformers`, :guilabel:`Keyforms`, :guilabel:`Relations`, :guilabel:`Object`, :guilabel:`UV`, :guilabel:`View`, :guilabel:`Overlays`, :guilabel:`Workspace`, :guilabel:`Help`, and :guilabel:`Other`.

Finding a Command
-----------------

To search the list to the command type in the search field, which reads ``Search by name or shortcut…``, to show only the commands whose name or shortcut matches.  Note, if the search matches a category then the entire section card remain visible.

To search by shortcut input click on the keyboard icon that rests on the right side of the search field.  The search field will light up in purple waiting for input.  Press the shortcut combination to filter by it.

If there are no matches there will be a message explaining why:

* ``No matching commands`` - No name or shortcut matches what you typed.
* ``Nothing is bound to Ctrl+K.`` - The shortcut that you pressed is not bound.
* ``Ctrl+K runs a built-in command that is not listed here.`` - The shortcut that you pressed runs a command that cannot be rebound.

Changing a Shortcut
-------------------

#. Click the shortcut of the command.  It reads ``Press a shortcut…``.
#. Press the keys you want.
#. If the keys already run another command, Umamo asks: ``Ctrl+S is already bound to “Save Puppet”.  Reassign it?``  :guilabel:`Reassign` gives the keys to this command, and the other command loses them.  :guilabel:`Cancel` backs out of changing the shortcut.

Press :kbd:`Escape` on its own to give up without a change.  A modifier key on its own is not a shortcut, so Umamo waits for the key that goes with it.

For a command that reads :guilabel:`Unbound`, click :guilabel:`Unbound` and press the keys.

Several Shortcuts for One Command
---------------------------------

A command can have as many shortcuts as you like.  Each bound shortcut has a row of its own under the command with these buttons beside it:

* :guilabel:`Remove Shortcut` - Removes that shortcut.
* :guilabel:`Add Shortcut` - On the first row of a command.  A new row will appear waiting for a shortcut to be pressed.
* :guilabel:`Move Up` - On every row after the first.  Moves that shortcut one place earlier.

The row order matters for what shortcut is displayed in the menus, command palette, and status bar.  They show the first shortcut assigned to a command so you should move the one you want to see to the top of the list.

.. figure:: /images/interface/keybind_shortcuts.webp

	A command with two shortcuts.

Resetting
---------

:guilabel:`Reset to Preset` removes every change you made and goes back to the preset as it comes.  It keeps the preset you chose.

Where Overrides Are Stored
==========================

The preset is saved in your settings file as ``input.keybinding.preset``, and your changes as ``input.keybinding.overrides``.  Overrides are a list of commands, each with its shortcuts in order.  The list of a command replaces every shortcut that the preset gives it.  A command with an empty list is unbound and a command that is not listed follows the preset.

.. code-block:: json

	{
		"input": {
			"keybinding": {
				"preset": "default",
				"overrides": {
					"file.saveAs": ["primary+shift+KeyS", "F12"],
					"mode.toggleEdit": []
				}
			}
		}
	}

``primary`` is the primary modifier, ``ctrl`` is the Control key itself, and keys are named by position: ``KeyS``, ``Digit1``, ``F9``, ``Tab``, ``ArrowLeft``, ``NumpadAdd``.  The dotted names of the commands are the ones that the command palette also searches.  See :doc:`/getting_started/configuration`.

Keys That Cannot Be Rebound
===========================

There are some keymap conventions that are global operating system conventions and can not be rebound.  There are also some keys that are hard coded for now, but intend to be rebindable in the future.

* :kbd:`Escape` and :kbd:`Enter` answer dialogs, cancel and confirm a transform in progress, and close menus and windows.  Default operating system conventions.  See :doc:`/interface/window_system`.
* :kbd:`X` and :kbd:`Z` lock the axis during a grab or a scale.  During a rotate in Pose Mode they choose the axis to rotate about in depth, and :kbd:`T` changes the surface.  These and others like them will be rebindable in the future.  See :doc:`/rigging/depth_rotation`.
* :kbd:`1` to :kbd:`8` pick from an open pie menu.  See :doc:`/interface/pie_menus`.
* Every key goes to a shortcut that is being captured, to a text field that is being typed in, and to an open menu.

You can bind these keys to commands and they will work whenever none of the above is going on.  A bare :kbd:`Escape` cannot be captured in the :guilabel:`Keybindings` category because it cancels the capture.  A modifier on its own and keys without a name in Umamo, such as media keys, cannot be bound.

Context
=======

A shortcut runs the same command everywhere, but the command may do different things in different places.

* **The area under the pointer.**  :kbd:`G` grabs vertices in the 2D Viewport and UVs in the UV Editor.  :kbd:`Shift-S` opens the Snap pie in one and the UV Snap pie in the other.  The zoom and framing keys work on the area that has the pointer.  See :doc:`/interface/window_system`.
* **The mode.**  A command only runs when it applies.  The keys for vertex tools do nothing in Object Mode.
* **An in progress command.**  A modal operation, an open pie menu, or an armed tool takes the keys first.

The command palette and the hints in the status bar show the commands of the area under the pointer.  See :doc:`/interface/command_palette` and :doc:`/interface/status_bar`.

.. seealso::

	* :doc:`/interface/settings`
	* :doc:`/appendices/default_shortcuts`
	* :doc:`/interface/command_palette`
	* :doc:`/getting_started/coming_from_cubism`
