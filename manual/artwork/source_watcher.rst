**********************
Watching Artwork Files
**********************

Umamo can watch the artwork files of the open puppet and either reload them automatically when they are saved or notify you that they changed.  See :doc:`/artwork/relinking_and_reloading` for what a reload does.

Files are watched at the paths recorded in the puppet.  A file without a path, which can happen on Android, is not watched.

Watch Modes
===========

The mode is set with :guilabel:`Watch Artwork Files` in the :guilabel:`Import` category of :menuselection:`Edit --> Settings…`.  See :doc:`/interface/settings`.

.. admonition:: Screenshot needed
	:class: screenshot-needed

	:Show: The Import category of the Settings window, with the Watch Artwork Files list open and its three choices: Reload Automatically, Notify Only, and Off.
	:Setup: Open Settings and go to Import.
	:Crop: The Settings window.
	:Save as: ``images/artwork/watch_mode_setting.png``
	:Caption: The Watch Artwork Files setting.

Reload Automatically
--------------------

This is the default.  A changed file is reloaded automatically as an undo step, the same as pressing the reload button.

The reload waits until you are not in the middle of something, such as a transform, a drag, a select tool, or a pie menu.

Notify Only
-----------

A notice is shown in the status bar and the reload button of the Sources editor gets an alert mark.  Nothing is reloaded until you press the button.  Use this mode to decide for yourself when new art comes in.

Off
---

Files are not watched.  Reload them with the reload button or :guilabel:`Reload Artwork` in the command palette.  The check when opening a puppet is also turned off.

How Changes Are Detected
========================

Every watched file is checked once a second for a change in size or modification time.  When one is seen:

#. Umamo waits until the file has stopped changing, since art programs often save in several steps.
#. The contents of the file are hashed and compared with the hash recorded in the puppet.
#. If the hash is different, the file is **pending** and is handled according to the watch mode.

Saving a file without changing its contents does not cause a reload.

If a watched file can no longer be found, a notice is shown in the status bar and the file is shown as missing in the Sources editor.  It is checked again when it comes back.  See :doc:`/artwork/relinking_and_reloading`.

Files Changed While Closed
==========================

When a puppet is opened, each artwork file is checked against what was recorded in the puppet file.  A model that came from a CMO3 has no recorded hashes, so the modification time is compared instead.

Files that changed are marked as pending, but they are never reloaded automatically at this point, even in :guilabel:`Reload Automatically` mode.  Press the reload button when you are ready.

The Header Indicator
====================

The reload button in the header of the Sources editor shows an alert mark while any watched file is pending.  Pressing it reloads all of the files.

The Sources editor is in the Texture workspace but not in the Modelling workspace.  The status bar notice is shown in every workspace, but only for a few seconds.  See :doc:`/editors/sources` and :doc:`/interface/workspaces`.

.. seealso::

	* :doc:`/artwork/relinking_and_reloading`
	* :doc:`/interface/settings`
	* :doc:`/editors/sources`
