**********
Navigation
**********

Navigation changes which part of the canvas the viewport shows and at what zoom.  It never changes the model and is not recorded in the undo history.  The UV Editor navigates in the same way.

Mouse
=====

* **Wheel** - Zooms in and out around the pointer.  Each notch zooms by the :guilabel:`Zoom Step` or by the larger :guilabel:`Coarse Zoom Step` with :kbd:`Shift` held.
* **Middle button** - Drag to pan.

View Commands
=============

These commands act on the 2D Viewport or UV Editor under the pointer.

Fit View
--------

.. admonition:: Reference
	:class: refbox

	:Command palette: :guilabel:`Fit View`
	:Shortcut: :kbd:`Ctrl-0`

Frames the whole model, centered.  In a UV Editor it frames the texture page or artwork, along with any mesh that extends past it.

Frame All
---------

.. admonition:: Reference
	:class: refbox

	:Command palette: :guilabel:`Frame All`
	:Shortcut: :kbd:`Home`

The same as :guilabel:`Fit View` in a viewport or UV Editor.  In the Keyform Sheet it frames all of the keys.  See :doc:`/areas/keyform_sheet`.

Frame Selected
--------------

.. admonition:: Reference
	:class: refbox

	:Menu: Context menu
	:Shortcut: :kbd:`NumpadDecimal`

Frames the selected objects or the selected texture coordinates in a UV Editor.

Actual Size (100%)
------------------

.. admonition:: Reference
	:class: refbox

	:Command palette: :guilabel:`Actual Size (100%)`
	:Shortcut: :kbd:`Ctrl-1`

Centers the view and sets the zoom to 100%, where one canvas pixel is one screen pixel.

Zoom In
-------

.. admonition:: Reference
	:class: refbox

	:Command palette: :guilabel:`Zoom In`
	:Shortcut: :kbd:`Ctrl-Equals`

Zooms in one step around the center of the area.  :guilabel:`Zoom In (Large Step)` on :kbd:`Ctrl-Shift-Equals` uses the coarse step.

Zoom Out
--------

.. admonition:: Reference
	:class: refbox

	:Command palette: :guilabel:`Zoom Out`
	:Shortcut: :kbd:`Ctrl-Minus`

Zooms out one step around the center of the area.  :guilabel:`Zoom Out (Large Step)` on :kbd:`Ctrl-Shift-Minus` uses the coarse step.

Zoom Region
-----------

.. admonition:: Reference
	:class: refbox

	:Command palette: :guilabel:`Zoom Region`
	:Shortcut: :kbd:`Shift-B`

Drag a box in the area to zoom the view so that the box fills it.  Press :kbd:`Escape` to cancel.

Zoom Step Settings
==================

The zoom steps are set in :menuselection:`Edit --> Settings…` under the :guilabel:`Viewport` category, in the :guilabel:`Navigation` card.  See :doc:`/interface/settings`.

:guilabel:`Zoom Step`
	The step of one wheel notch, from 0.1 to 100 percent.  The default is 1.

:guilabel:`Coarse Zoom Step`
	The step used with :kbd:`Shift` held and by the Large Step commands.  The default is 5.

Per-Area Views
==============

Every area has its own view, so two 2D Viewports can show different parts of the model at different zooms.  An area fits the model the first time it is shown.

An area that is switched between a 2D Viewport and a UV Editor keeps a separate view for each.  The views are saved into the puppet file.

The percentage at the bottom left of the area is its current zoom.  It can be hidden by turning off :guilabel:`General Information` in the overlays.  See :doc:`/areas/viewport_2d/overlays`.

Navigation During a Transform
=============================

An area cannot be panned or zoomed while a transform, a select tool, or Zoom Region is active in it.  Some tools use the wheel and middle button for something else:

* **Proportional editing** - The wheel changes the size of the influence.
* **Circle Select** - The wheel changes the size of the brush and the middle button removes from the selection.
* **Rotate in depth** - In Pose Mode with an axis locked, :kbd:`Ctrl`-wheel moves the pivot behind or in front of the art.  See :doc:`/rigging/depth_rotation`.

Other areas can still be navigated while the operation is running.

Pen and Touch
=============

Pinch and two-finger gestures are not supported yet.  Use the view commands instead.  See :doc:`/interface/pen_and_touch`.

.. seealso::

	* :doc:`/areas/viewport_2d/overlays`
	* :doc:`/areas/uv_editor/index`
	* :doc:`/interface/settings`
	* :doc:`/interface/pen_and_touch`
