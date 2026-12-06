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

The shortcut of a command is shown at the right end of its menu row, in the command palette, and in the hints on the status bar.

Presets
=======

A preset is a complete keymap to start from.  Choose one in Quick Setup or in the :guilabel:`Keybindings` category of Settings.  See :doc:`/interface/settings`.  Switching presets keeps the changes you have made to single bindings, because they are laid over whichever preset is chosen.

Default
-------

A compact set, similar to Blender.  Tools have a key of their own: :kbd:`G` grabs, :kbd:`R` rotates, :kbd:`S` scales, :kbd:`Tab` toggles Edit Mode, and :kbd:`Ctrl-Tab` toggles Pose Mode.  :kbd:`A` selects all, :kbd:`H` hides, and :kbd:`1`, :kbd:`2`, and :kbd:`3` change the select mode.  The command palette is on :kbd:`Ctrl-P` and :kbd:`Space`, and zooming is on :kbd:`Ctrl-Equals` and :kbd:`Ctrl-Minus`.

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

Editing Bindings
================

:guilabel:`Keybindings` in Settings lists every command that has a name, with its shortcut at the right.

.. figure:: /images/interface/keybind_window.png

	The Keybindings category of Settings.

To change a shortcut:

#. Click the shortcut of the command.  It reads ``Press a shortcut…``.
#. Press the keys you want.
#. If the keys already run another command, Umamo asks: ``Ctrl+S is already bound to “Save Puppet”.  Reassign it?``  :guilabel:`Reassign` gives the keys to this command, and the other command loses them.  :guilabel:`Cancel` backs out of changing the shortcut.

Press :kbd:`Escape` on its own to give up without a change.  A modifier key on its own is not a shortcut, so Umamo waits for the key that goes with it.

The small button at the right of a row clears the shortcut, and it reads :guilabel:`Unbound` afterwards.  The row shows one shortcut for a command, the first it has.  Changing it replaces that one, and a command's other shortcuts stay.

:guilabel:`Reset to Preset` removes every change you made and goes back to the preset as it comes.  It keeps the preset you chose.

Where Overrides Are Stored
==========================

The preset is saved in your settings file as ``input.keybinding.preset``, and your changes as ``input.keybinding.overrides``.  Overrides are a list of shortcuts, each with the command it runs.  A shortcut with an empty command is unbound: it hides a shortcut of the preset.

.. code-block:: json

	{
		"input": {
			"keybinding": {
				"preset": "default",
				"overrides": {
					"primary+shift+KeyS": "file.saveAs",
					"Tab": ""
				}
			}
		}
	}

``primary`` is the primary modifier, ``ctrl`` is the Control key itself, and keys are named by position: ``KeyS``, ``Digit1``, ``F9``, ``Tab``, ``ArrowLeft``, ``NumpadAdd``.  The dotted names of the commands are the ones that the command palette also searches.  See :doc:`/getting_started/configuration`.

Keys That Cannot Be Rebound
===========================

There are some keymap conventions that are global operating system conventions and can not be rebound.  There are also some keys that are hard coded for now, but intend to be rebindable in the future.

* :kbd:`Escape` and :kbd:`Enter` answer dialogs, cancel and confirm a transform in progress, and close menus and windows.  Default operating system conventions.  See :doc:`/interface/window_system`.
* :kbd:`X` and :kbd:`Z` lock the axis during a grab or a scale.  These and others like them will be rebindable in the future.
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
