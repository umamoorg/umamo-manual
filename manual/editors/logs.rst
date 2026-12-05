****
Logs
****

The Logs area shows application messages such as file operations, errors, notices, and other diagnostics.  If you're having an issue with the application this is the place to look when debugging.  The developers of Umamo will also ask you for a log export from here if you ask for help.

.. admonition:: Screenshot needed
	:class: screenshot-needed

	:Show: A Logs editor in an area, with about a dozen lines, the Copy to Clipboard and Export to File buttons at the right of its header, and at least one warning line and one error line, so the colors can be told apart.
	:Setup: Start Umamo, open a model, try to import a file that is not a model (an error), and switch an area to Logs.
	:Crop: The Logs area, with its header.
	:Save as: ``images/editors/logs.png``
	:Caption: The Logs editor.

Reading the Log
===============

The log lists the lines in the order they were written, oldest at the top.  Each line is colored by its severity:

* **Information** - Provides general information about an action the application performed.
* **Warnings** - Something that is important to note, but won't stop the application from functioning.
* **Errors** - A major error that may stop the application from functionaing properly.

The editor keeps the last 2000 lines.  Older lines are dropped from the editor, but the log file of the session still has them.  See `Session Log Files`_.

There are two buttons are at the right end of the header for copying and exporting the logs.

Copy to Clipboard
=================

The second button from the right in the header copies every line in the editor to the clipboard as plain text.

Exporting to a File
===================

The second button, :guilabel:`Export to File…`, writes the log lines to a text file.  A file dialog will appear asking where to save the log.

Session Log Files
=================

Log files are written out per application session and are regularly rotated with the last ten sessions being kept.  To see all of the log files go to :menuselection:`Help --> Open Log Folder…`.  See :doc:`/getting_started/configuration` for where the folder is and :doc:`/troubleshooting/reporting_bugs` for what to do with log files.

.. seealso::

	* :doc:`/getting_started/configuration`
	* :doc:`/troubleshooting/reporting_bugs`
