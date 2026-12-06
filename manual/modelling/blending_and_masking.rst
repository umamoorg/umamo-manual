********************
Blending and Masking
********************

How a drawable is drawn onto the model is set by its opacity, how its colors blend with what is behind it, how it is tinted, and where it is masked by other drawables.  The fields for these settings are in the Data tab of the Properties editor.  See :doc:`/editors/properties/data_tab`.

Some of these settings need a newer version of Cubism.  See `Runtime Target Limits`_.

.. admonition:: Screenshot needed
	:class: screenshot-needed

	:Show: The same piece of art three times, side by side: drawn normally, drawn with a different blend mode, and masked by another drawable with Invert Mask on.
	:Setup: Use a model with the runtime target No Target.  Duplicate a drawable that overlaps another, and set the blend mode of one, and the mask of another.
	:Crop: The viewport, around the three drawables.
	:Save as: ``images/modelling/blend_and_mask.png``
	:Caption: Blend mode and mask on the same art.

Opacity
=======

How much of the drawable shows, from 0, which is invisible, to 1, which is fully opaque.  It is keyable, so a drawable can fade in and out as a parameter moves.  Opacity is not the same as visibility: hiding a drawable only affects how it is displayed in Umamo, but opacity is part of the model.  See :doc:`/modelling/parts_and_drawables`.

Opacity is also on:

* **Deformers** - The opacity of a warp or rotation deformer scales everything that it moves, including the deformers nested in it.
* **Isolated parts** - The opacity of the layer, which is applied once to everything that the part draws.  See `Isolated Parts and Composites`_.

Blend Mode
==========

How the colors of the drawable mix with the colors behind it.  It is set with the :guilabel:`Blend` list and is not keyable.  The default is :guilabel:`Normal`, which draws the drawable over what is behind it.

The other modes work as they do in a paint program:

.. list-table::
	:header-rows: 1

	* - Group
	  - Modes
	  - Description
	* - Lighten
	  - :guilabel:`Additive`, :guilabel:`Additive (Glow)`, :guilabel:`Lighten`, :guilabel:`Screen`, :guilabel:`Color Dodge`
	  - Make what is behind lighter.  Used for glows and highlights.
	* - Darken
	  - :guilabel:`Darken`, :guilabel:`Multiply`, :guilabel:`Color Burn`, :guilabel:`Linear Burn`
	  - Make what is behind darker.  Used for shadows and shading.
	* - Contrast
	  - :guilabel:`Overlay`, :guilabel:`Soft Light`, :guilabel:`Hard Light`, :guilabel:`Linear Light`
	  - Lighten the light areas and darken the dark areas.
	* - Color
	  - :guilabel:`Hue`, :guilabel:`Color`
	  - Take the hue, or the hue and the saturation, from the drawable and the rest from what is behind.
	* - Legacy
	  - :guilabel:`Additive (Legacy)`, :guilabel:`Multiply (Legacy)`
	  - The two blend modes that Cubism had before 5.3.

Imported artwork keeps its blend modes.  The blend mode of a layer becomes the blend mode of its drawable, and a mode that Umamo does not have is imported as :guilabel:`Normal` or as the nearest mode.  See :doc:`/artwork/supported_formats`.

The full list and the modes that each runtime target allows are in :doc:`/editors/properties/data_tab`.

Alpha Mode
==========

The blend mode sets how colors mix.  The **alpha mode** sets how the transparent areas of the drawable combine with what is behind it.  It is set with the :guilabel:`Alpha` list and is a Cubism 5.3 feature.

:guilabel:`Over`
	The default.  The drawable is stacked on what is behind it.  Every version of Cubism before 5.3 draws this way.

:guilabel:`Atop`
	The drawable is only drawn over art that is already there.

:guilabel:`Out`
	The drawable erases what is behind it instead of being drawn.

:guilabel:`Conjoint` and :guilabel:`Disjoint`
	Change how the soft edges of the drawable overlap with those behind it.

The :guilabel:`Alpha` row is not shown when the blend mode is one of the two legacy modes, which ignore it.

Multiply Color and Screen Color
===============================

Two colors tint a drawable without changing its art:

:guilabel:`Multiply Color`
	Multiplies the colors of the drawable, which darkens and tints it.  White leaves the drawable unchanged.

:guilabel:`Screen Color`
	Screens a color over the drawable, which lightens it.  Black leaves the drawable unchanged.

Both are keyable, so a tint can change with a parameter, such as a blush that appears with an expression or a shadow that falls over a face as it turns.  Deformers have them too, where they tint everything that the deformer moves, and so do isolated parts, where they tint the whole layer.  Both need a runtime target of Cubism 4.2 or later.

Masks
=====

A **mask** clips a drawable to the shape of other drawables.  The masked drawable only shows where its masks have art.  For example, a mask keeps an eye inside its socket or a highlight on the surface that it lies on.

Masked By
---------

The :guilabel:`Masked By` list holds the drawables that clip this one.  Add a drawable by typing its name in the field, or with the dropper and a click in the viewport or the Outliner.  Any drawable except the drawable itself can be a mask.  The list is not keyable.  See :doc:`/editors/properties/data_tab`.

A mask is still drawn like any other drawable.  To use only its shape, hide it.  A hidden drawable is still deformed and still masks.

A layer that clips to the layer below it in the artwork file is imported already masked by that layer.  See :doc:`/artwork/importing`.

Invert Mask
-----------

:guilabel:`Invert Mask` makes the drawable show only where its masks have no art.  It needs a runtime target of Cubism 4.0 or later.

Isolated Parts and Composites
=============================

A part whose group mode is :guilabel:`Isolated` is drawn in two steps.  First everything inside it is drawn together on a layer of its own.  Then that layer is drawn onto the model.  The layer is the **composite** of the part, and it has the settings of a drawable: :guilabel:`Opacity`, :guilabel:`Blend`, :guilabel:`Alpha`, :guilabel:`Multiply Color`, :guilabel:`Screen Color`, :guilabel:`Masked By`, and :guilabel:`Invert Mask`.  This is the offscreen drawing of Cubism 5.3.

Because the contents are drawn as one layer:

* The opacity is applied once to the finished layer.  Overlapping drawables that are faded separately show through each other.
* The blend mode, tint, and masks of the part apply to everything inside it as a unit.

The opacity and the two colors of the composite are keyable.  Its blend mode, alpha mode, and masks are not.

:guilabel:`Masked By` of a composite can hold parts as well as drawables.  A part stands for all of the drawables inside it, including drawables that are added or removed later.  A part cannot mask itself.  Cubism can only mask by drawables, so a CMO3 or MOC3 export writes the drawables in place of the part.  The clipping looks the same, but only an UMA file keeps the part as the mask.

The settings of the composite are kept when the group mode is changed.  Changing to :guilabel:`Grouped` and back to :guilabel:`Isolated` restores them.

A folder of an artwork file with a blend mode other than Normal or an opacity below 100% is imported as an isolated part with that blend mode and opacity.  See :doc:`/artwork/importing`.

Runtime Target Limits
=====================

Each setting on this page was introduced in a version of Cubism.  The runtime target of the puppet sets which runtime the model is made for, and Umamo hides the settings that the target cannot play.  See :doc:`/files/runtime_targets`.

.. list-table::
	:header-rows: 1

	* - Setting
	  - Introduced in
	  - On an older target
	* - :guilabel:`Invert Mask`
	  - Cubism 4.0
	  - The checkbox is hidden.  A MOC3 export keeps an existing inverted mask, because every MOC3 version can store it.
	* - :guilabel:`Multiply Color`, :guilabel:`Screen Color`
	  - Cubism 4.2
	  - The rows are hidden.  A MOC3 export resets the colors and drops their keys.
	* - The new blend modes and :guilabel:`Alpha`
	  - Cubism 5.3
	  - The list only has :guilabel:`Normal` and the two legacy modes.  A MOC3 export changes a newer mode to the nearest older one: the Additive modes become :guilabel:`Additive (Legacy)`, :guilabel:`Multiply` becomes :guilabel:`Multiply (Legacy)`, and every other mode becomes :guilabel:`Normal`.  The alpha mode becomes :guilabel:`Over`.
	* - :guilabel:`Isolated` parts
	  - Cubism 5.3
	  - The group mode is not offered.  A MOC3 export makes an isolated part :guilabel:`Grouped`, so its contents keep one place in the stack but are no longer drawn as one layer.

The runtime target only limits what can be *authored*.  Nothing is removed from the puppet: a model that already uses one of these settings keeps it, Umamo still draws it, and its control stays visible so that it can be changed.  An UMA file and a CMO3 file store all of them.  Only a MOC3 export strips them, and it reports what it changed, so exporting again with a higher target brings the settings back.  A part used as a mask works on every target because it is written as drawables.  See :doc:`/files/export_notices`.

.. seealso::

	* :doc:`/editors/properties/data_tab`
	* :doc:`/modelling/parts_and_drawables`
	* :doc:`/files/runtime_targets`
