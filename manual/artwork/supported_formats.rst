*************************
Supported Artwork Formats
*************************

Umamo reads layered files from Photoshop, Clip Studio Paint, and Krita, as well as flat images.  Artwork files are only read and are never modified by Umamo.

For the other formats that Umamo reads and writes, such as the Cubism formats, see :doc:`/files/format_support`.

.. list-table::
	:header-rows: 1

	* - Format
	  - Made by
	  - Support
	* - PSD (``.psd``)
	  - Photoshop
	  - Complete for the supported color modes.
	* - CLIP (``.clip``)
	  - Clip Studio Paint
	  - Implemented, but not fully tested and has known blending issues.
	* - KRA (``.kra``)
	  - Krita
	  - Complete for paint layers and groups.
	* - PNG, BMP, JPEG, WebP, TIFF
	  - Any program
	  - Read as a single layer.

Formats are detected by the contents of the file, not its extension.

Layered Formats
===============

The following is read from a layered file:

* **Raster layers** become drawables.
* **Folders** become parts.  A folder with a blend mode other than Normal or an opacity below 100% becomes an *Isolated* part.  Other folders become *Pass Through* parts.  See :doc:`/editors/properties/data_tab`.
* The **name**, **visibility**, **opacity**, **blend mode**, and **clipping** of each layer and folder.
* The **position** and **size** of each layer.

Layers that do not store pixels, such as text, vector, fill, and adjustment layers, are skipped.  See :doc:`/artwork/importing`.

Layer masks are applied to the transparency of the layer when the file is read.  They are not kept as separate masks.

PSD
---

* **Color modes** - RGB, grayscale, indexed color, and 1-bit bitmaps at 8 or 16 bits per channel.  16-bit channels are reduced to 8 bits.
* **Not supported** - CMYK, Lab, multichannel, and duotone files, 32 bits per channel, and PSB files.  Convert these to RGB in Photoshop first.
* **Blend modes** - All Photoshop modes are read.  *Dissolve* is read as Normal.  See `Blend Modes`_.

CLIP
----

* **Color modes** - RGB, grayscale, and monochrome.  16-bit and high dynamic range files are not supported and their layers are imported blank.
* **Blend modes** - All Clip Studio Paint modes are read, but some are drawn slightly differently.  See `Blend Modes`_.

CLIP support has been tested on fewer files than the other formats.  If a CLIP file is imported incorrectly, please report it.  See :doc:`/troubleshooting/reporting_bugs`.

KRA
---

* **Color modes** - RGBA and grayscale with transparency at 8, 16, and 32 bits per channel.  CMYK and Lab are not supported.
* **Inherit Alpha** - Read as a clipping layer.
* **Skipped** - Adjustment, generator, clone, vector shape, and file layers, reference images, and all mask layers.
* **Channel switches** - Not kept.  Layers are read with all of their channels on.

Blend Modes
-----------

.. list-table::
	:header-rows: 1

	* - Imported as
	  - Modes
	* - The same mode
	  - Normal, Darken, Multiply, Color Burn, Linear Burn, Lighten, Screen, Color Dodge, Add (Additive), Add Glow (Additive (Glow)), Overlay, Soft Light, Hard Light, Linear Light, Hue, Color
	* - The nearest mode
	  - Clip Studio Paint's *Glow Dodge* becomes Color Dodge.
	* - Normal
	  - Subtract, Darker Color, Lighter Color, Vivid Light, Pin Light, Hard Mix, Difference, Exclusion, Saturation, Luminosity, Divide

A note is written to the log for each layer whose mode was changed.  Some blend modes need a newer runtime target.  See :doc:`/editors/properties/data_tab`.

Flat Images
===========

A PNG, BMP, JPEG, WebP, or TIFF file is read as a single layer the size of the image, named for the file.

Layer Identity
==============

Each layer is given a **key** when it is imported, which is used to find the same layer again when the file is reloaded.  The key depends on the format:

.. list-table::
	:header-rows: 1

	* - Format
	  - Key
	  - Survives renaming or moving the layer
	* - KRA
	  - The layer's UUID
	  - Yes
	* - CLIP
	  - The layer's UUID
	  - Yes
	* - PSD with layer IDs
	  - The Photoshop layer ID
	  - Yes
	* - PSD without layer IDs
	  - The name of the layer and its position in the file
	  - No
	* - Flat image
	  - The name of the file
	  - No

Photoshop writes layer IDs.  Other programs that write PSD files, such as Clip Studio Paint, Krita, and GIMP, may not.  The Sources editor shows ``Bound`` for a layer with a stable key and ``Bound by name`` otherwise.  See :doc:`/editors/sources`.

When a layer with a name-based key is renamed or reordered, its binding is marked for review.  Umamo can usually find the layer again by its name, folder, position, size, and pixels.  See :doc:`/artwork/relinking_and_reloading`.

Feature Support
===============

.. list-table::
	:header-rows: 1

	* - Feature
	  - PSD
	  - KRA
	  - CLIP
	  - Flat
	* - Layers and folders
	  - Yes
	  - Yes
	  - Yes
	  - One layer
	* - Hidden layers and folders
	  - Yes
	  - Yes
	  - Yes
	  - —
	* - Opacity
	  - Yes
	  - Yes
	  - Yes
	  - —
	* - Blend modes
	  - Yes
	  - Yes
	  - Yes, with issues
	  - —
	* - Clipping to the layer below
	  - Yes
	  - Inherit Alpha
	  - Yes
	  - —
	* - Layer masks
	  - Applied to the layer
	  - Skipped
	  - Applied to the layer
	  - —
	* - Text, vector, and adjustment layers
	  - Skipped
	  - Skipped
	  - Skipped
	  - —
	* - Stable layer key
	  - If the file has layer IDs
	  - Yes
	  - Yes
	  - No

.. seealso::

	* :doc:`/artwork/importing`
	* :doc:`/artwork/relinking_and_reloading`
	* :doc:`/files/format_support`
