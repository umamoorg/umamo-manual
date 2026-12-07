*************
Release Notes
*************

These are the changes in each version of Umamo, newest first.  Umamo is early alpha software, and a version can include breaking changes.  They are listed first under Changed.  See :doc:`/getting_started/updating`.

0.6.0
=====

Released on 2026-12-03.

Added
-----

* **Format** - A UMA file now stores the depth of each warp lattice point, so that the Depth Rotation and To Shape tools can understand 3D depth.
* **Internationalization** - 简体中文 (Simplified Chinese) and 繁體中文 (Traditional Chinese) are now available as partial translations.
* **Internationalization** - Bahasa Indonesia (Indonesian) is now available, thanks to Karkovb and ARS.
* **Keyform Sheet, Parameters** - Hold :kbd:`Ctrl` while scrubbing to snap to keys.  This is the Control key itself, also on MacOS.
* **Keymap** - A command can now be bound to more than one shortcut.
* **Keymap, UI** - :guilabel:`Hide Unselected` (:kbd:`Shift-H`) and :guilabel:`Unhide All` (:kbd:`Alt-H`) are new commands.
* **Operation Strip** - Grabbing lattice points now has a :guilabel:`Move Depth` option.
* **Outliner** - Deformers now have a visibility toggle.
* **Parameters** - The context menu of a parameter has a :guilabel:`Control` submenu, to override the setting with a slider, dial, pad, or two dials.
* **Parameters** - Repeating parameters are now implemented.  They show a circular dial and draw in their own accent color.  See :doc:`/rigging/parameters`.
* **Parameters** - Dragging the slider or the 2D pad of a repeating parameter past an end wraps the pointer around to the other end.
* **Parameters** - The 2D pad shows the keys of its parameters as lines and pips.  Hold :kbd:`Ctrl` while dragging to snap to them.
* **Parameters** - Each parameter can now hold a note.  Umamo also handles the parameter description field of a CMO3.
* **Pose Mode** - 3D Depth Rotation can change the lattice surface shape between unchanged, flat, cylinder, or sphere.
* **Pose Mode** - 3D Depth Rotation can set the Y axis depth forwards or backwards, to set the Y origin of a warp lattice rotation.
* **Pose Mode** - :guilabel:`To Shape (Cylinder)` and :guilabel:`To Shape (Sphere)` bend the lattice of a warp deformer into those shapes.  See :doc:`/rigging/depth_rotation`.
* **Properties** - The relation pickers (:guilabel:`Masked By`, :guilabel:`Parent Deformer`, and :guilabel:`Parent Part`) now have context menus.
* **Properties** - The :guilabel:`Parent Deformer` relation picker can now pick from the deformers in the 2D Viewport and the Outliner.
* **Settings** - The keybindings interface has been revamped, with categories and search.
* **Sidebar** - The :guilabel:`Transform` section of the :guilabel:`Item` tab now has a :guilabel:`Depth` field for the selected lattice points.
* **UI** - A new :guilabel:`Select` menu and context menu have :guilabel:`Select All of Type` and :guilabel:`Invert Selection of Type`.
* **UI** - The command palette now shows the icon of each command beside its name.
* **UI** - The status bar now shows a progress bar while a CMO3 or a MOC3 is exported.
* **UI** - Viewport Overlays has a new Lattice section.  :guilabel:`Dim Back-Facing` and :guilabel:`Back-Facing Opacity` dim the back sides of the lattice, to show which cells are facing away.
* **UI** - The pointer now shows a busy hourglass while opening, saving, importing, or exporting.

Changed
-------

* **Keymap** - Breaking change: Custom keybindings are now stored per command.  Keybindings that were customized in 0.5.0 and earlier are reset to the preset and need to be set again.  See :doc:`/interface/keymap`.
* **Internationalization** - The 한국어 (Korean) translation has been updated.
* **Keyform Sheet** - The summary mark of a collapsed group is drawn half filled when only some of the keys under it are selected.
* **Parameters** - Scrubbing the number field of a parameter now previews the pose live.
* **Settings** - The unused Off-key colors have been removed from the Mesh Editing colors.
* **Settings** - The Settings window has been redesigned to match the rest of the interface, and settings now have tooltip descriptions.
* **UI** - Clicking the decrease and increase chevrons on the value field of a parameter now changes it by about a tenth of its range.
* **UI** - Dragging a workspace tab now slides the other tabs aside to show where it will land.
* **UI** - A menu bar entry or a command button is now grayed out exactly when its command is unavailable, such as :menuselection:`File --> Import --> Artwork…` with a MOC3 open.
* **UI** - Pie menus now place their choices clockwise from West in numerical order, so that the numeric input choice is in the same place on every pie menu.
* **UI** - :guilabel:`Rename Workspace`, :guilabel:`Duplicate Workspace`, and :guilabel:`Delete Workspace` are now registered commands.
* **UI** - Scrubbing a number input now scales with the distance that the pointer moves.
* **UI** - The Snap pie and the Snap submenu of the 2D Viewport context menu now list the snaps in the same order as the Snap menu in the header.
* **UI** - Undo and Redo are no longer listed in the command palette while there is nothing to undo or redo.

Fixed
-----

* **File** - Opening the application with a supplied file no longer fails to show a notice when the file is damaged.
* **Format** - CMO3 exports now write 15 as the EditorEdition.  This stops the Cubism Editor from saying that a CMO3 exported from Umamo was created in the free version of the Cubism Editor.
* **Format** - CMO3 and MOC3 import no longer loops forever during keyform grid compaction.  See :issue:`332`.
* **Format** - CMO3 export now writes the visibility of a deformer.
* **Format** - MOC3 export now sorts empty parts into their correct positions.  See :issue:`415`.
* **Format** - MOC3 export now shows a notice when a keyed channel, or the keyforms of an object, have to be written as a constant.
* **Format** - MOC3 export now writes the draw order range of each part across the keyforms of all its children.  See :issue:`331`.
* **Keyform Sheet** - Box selecting over the summary mark of a collapsed group now selects the keys under it.
* **Keyform Sheet** - Zooming or panning the sheet in the middle of a scrub or a key drag no longer drops the gesture.
* **Keymap** - :kbd:`Ctrl-Q` (:kbd:`Cmd-Q` on MacOS) now closes the application.
* **MacOS** - A hidden 1x1 helper window no longer steals input focus and file operations.  Files now open when Umamo is already running, and Umamo can be quit from the Dock.
* **Runtime** - Inserting keys is 25% to 100% faster.  See :issue:`416`.
* **UI** - Buttons inside a text field, such as the clear button of a search field, now show the arrow pointer instead of the text cursor.
* **UI** - Clicking a menu bar entry, a dropdown, or a select field again while its menu is open now closes the menu instead of reopening it.
* **UI** - Workspace tabs can no longer be dragged outside of the workspace tab strip.

0.5.0
=====

Released on 2026-11-07.

Added
-----

* **Internationalization** - Initial Français (French) translation.  Thank you to skueee (Robin Brams) for the translation.
* **Keyform Sheet** - Every row that holds an unkeyed edit shows an orange pending circle.
* **Keyform Sheet** - :guilabel:`Insert Key by Type` (:kbd:`K`) opens a pie to key the lattice, the opacity, the colors, or all of them of a posed warp.
* **Mesh** - :guilabel:`Generate Mesh from Art` (:kbd:`Shift-M`) builds a new mesh from the opaque pixels of the art, for the selected drawables.
* **Mesh** - :guilabel:`Generate Quad Mesh` replaces a mesh with a quad around its art and any glued vertices.
* **Pose Mode** - A new editor mode, for shaping the lattice of a warp and keying it to parameters.  It is on :kbd:`Ctrl-Tab` and in the mode menu of the 2D Viewport.
* **Pose Mode** - :kbd:`Alt-Q` over overlapping lattices opens the overlap picker, to choose the warp to pose.
* **Properties** - A Data tab for warp deformers.
* **Runtime Target** - A new Ayagami (Cubism 5.3 Equivalent) target, for the Cubism 5.3 and MOC3 version 6 build of Ayagami.
* **Settings** - The :guilabel:`Colors` category has a new Deformers section, with the lattice idle, selected, active, unkeyed, and hovered colors.
* **Settings** - The :guilabel:`Import` category has new settings for the initial mesh and the mesh generation preset.
* **Settings** - The :guilabel:`Viewport` category has new settings for the default toolbar and sidebar visibility, the UV grid scale, and the UV grid subdivisions.
* **UI** - Inverse Square and Random falloff curves are now available for proportional editing.
* **UI** - Right-clicking in the 2D Viewport opens a context menu of the common commands of the current mode.
* **UI** - Snap is now available in the UV Editor, including in Object Mode.
* **UI** - The status bar now shows a progress bar while a puppet opens, artwork is added or reloaded, meshes are generated, or the atlas is packed.
* **UI** - The viewport sidebar is now functional.
* **UI** - Viewport Overlays has a new :guilabel:`Show Overlays` toggle and dropdown at the end of the headers of the 2D Viewport and the UV Editor.  The choices are saved per puppet.
* **UI** - Viewport Overlays has more controls: the grid scale and subdivisions, the wireframe opacity and culling, the selection tint, and the warp lattices.
* **Warp Deformers** - :guilabel:`Create Warp Deformer` wraps the selected drawables or parts in a new warp.
* **Warp Deformers** - Edit Mode now edits the rest lattice of a warp.
* **Warp Deformers** - Object Mode can now grab, rotate, scale, and duplicate whole warps.
* **Warp Deformers** - Warp deformers can now be seen, selected, and edited in the 2D Viewport.

Changed
-------

* **Format** - Breaking change: A UMA file now stores two position arrays for meshes, local and world.  Files that were saved before 0.5.0 do not load in 0.5.0 and later.  See :doc:`/files/uma`.
* **Diagnostics** - The command line tool now prints a warning if it cannot find the ``cdi3.json`` sidecar of a MOC3.
* **Diagnostics** - The ``--puppet`` flag of ``dump`` now prints the group tree of the parameters and the linked parameters.  See :doc:`/command_line/dump`.
* **Keyform Sheet** - Keys can no longer be inserted, removed, or moved in Edit Mode.
* **Language** - Menus, dialogs, and notices now say Puppet (UMA, CMO3, or MOC3), Artwork (PSD, CLIP, or KRA), and File consistently, in English and Japanese.  These replace "document" and "model", and they are the terms of this manual.
* **Mesh** - Layers that are added from artwork now start with a mesh generated from their art instead of a quad.
* **Runtime Target** - The existing Ayagami (Cubism 5.0 Equivalent) target has been renamed from ``ayagami`` to ``ayagami50``.
* **Source Artwork** - Adding artwork to a puppet that was created from an imported MOC3 is now refused, and a notice says to export a CMO3 and add the artwork to that.
* **Splash Screen** - New splash screen art by RAHIBIZ.
* **UI** - The mode dropdown chip of the 2D Viewport is now pinned instead of collapsing into the more chip.
* **UI** - The Object and Data tabs of the Properties area show the active item when several are selected, and keep showing the last active item after a deselect.
* **UI** - Keybindings can now use the Control key itself, separate from the primary modifier (Command on MacOS).

Fixed
-----

* **Format** - CMO3 export no longer duplicates the mirrored meshes of a puppet that was imported from a MOC3.
* **Format** - CMO3 export no longer warns that a glue could not be exported when the meshes on both sides of it were remeshed.
* **Format** - A CMO3 exported from a puppet that lacked parameter groups was written with the root missing all of its parameters, which broke later imports of that CMO3.
* **Format** - CMO3 export writes the opacity of a part keyform even when it is empty.
* **Format** - MOC3 export now refuses to export an art mesh with more than 65,536 vertices, instead of writing wrapped triangle indices.
* **Outliner, Parameters** - Dropping a row on the lower edge of the row directly above it no longer sends it to the end of its list, and it stays in place instead.
* **UI** - Escape and the keyboard shortcuts no longer stop working after a number field in the settings is confirmed with :kbd:`Enter`.
* **UI** - The tooltip could sometimes block clicking when it overflowed from its default position.
* **UI** - Turning on proportional editing from the operation strip of the UV Editor no longer resets the proportional radius of the 2D Viewport to its default.
* **Viewport** - Glue stays welded after its meshes are regenerated, keyed, or re-parented.  Deleting a glued drawable no longer leaves a stray weld on other glue.
* **Viewport** - Source artwork that is too large for the maximum texture size of the GPU is scaled down instead of failing to upload.

0.4.0
=====

Released on 2026-10-02.

From this version the ``-dev`` suffix is dropped for production releases, because of a change to the build script.

Added
-----

* **Format** - A new native UMA file format.  See :doc:`/files/uma`.
* **Format** - A UMA file remembers the open branches, filters, and tab of each area, and the texture choice of the UV Editor.
* **Format** - A UMA file reopens to the pose, the selection, the mode, the cursors, the pivot and proportional editing settings, and the pan and zoom of each viewport that it was saved with.
* **Format** - The ``.uma`` file type is now declared for the desktop packages, for Android, and in the freedesktop files of the Linux build, which register it per user.
* **UI** - A Quick Setup splash screen opens on first launch, to select the basic settings.
* **UI** - The unsaved-changes prompts when replacing the open puppet or quitting now offer :guilabel:`Save`, :guilabel:`Don't Save`, and :guilabel:`Cancel`.
* **UI** - Quitting the application now asks to save a puppet that has unsaved changes.
* **UI** - Umamo now opens to a new puppet by default, with :guilabel:`New` and :guilabel:`Open` available in the File menu.
* **UI** - Files can now be dragged and dropped on the window.  Puppet files are opened, and artwork is added to the open puppet.
* **UI** - When a text entry box is active, the mouse cursor now shows the text entry cursor everywhere, to show that text entry is active.
* **UI** - :guilabel:`Previous Workspace` and :guilabel:`Next Workspace` are now in the Workspace menu.
* **UI** - The Properties area and the Operation Strip now have hover tooltips.
* **UI** - At startup, a notification with instructions appears if the memory option is not set or there is not enough system RAM.  This applies to JAR based distributions.
* **UI** - The text of an alert can now be selected and copied.
* **UI** - :menuselection:`Help --> Check for Updates…` checks for a newer version.  There is also an update check on startup, which can be turned off.  See :doc:`/getting_started/updating`.
* **Parameters** - The parameters are now searchable.
* **Source Artwork** - The operation strip now offers to adjust the canvas placement of imported artwork to an existing puppet.  The alignment and the offset can be changed.
* **Source Artwork** - Hovering a layer, art, or drawable row in the Sources area previews its art.
* **Source Artwork** - A new Import preference shows the layer positions of the Sources area measured from the world axes, instead of from the top-left corner of the artwork file.
* **Export** - Image export of the current 2D Viewport, with options for transparent, solid, and grid backgrounds.
* **Diagnostics** - Desktop sessions now write the log into the ``umamo/logs`` directory.
* **Diagnostics** - :menuselection:`Help --> Open Log Folder…` opens the folder that holds the session logs.
* **Diagnostics** - Starting the desktop application with ``--self-check`` runs a headless check of its Java runtime, native libraries, and file formats, prints the results, and exits.
* **Packaging** - Apple silicon Macs now have a ``.dmg`` and ``.app`` download that bundles Java 27.  Intel Macs keep using the ``.jar`` for now.
* **Packaging** - A JAR that is started without a memory option restarts itself with room for up to half of the system RAM, when the default of Java would give Umamo less than 3 GB.
* **Packaging** - Installers are now built: an MSI for Windows, a DEB and an RPM for Linux, and a DMG for MacOS ARM64.  See :doc:`/getting_started/installing`.
* **Packaging** - The MacOS ARM64 DMG and APP are now signed and notarized.
* **Packaging** - The Linux RPM and the ``SHA256SUMS.txt`` of each release are signed with the Umamo release key, and every release is now attested.  See :doc:`/getting_started/verifying_downloads`.

Changed
-------

* **UI** - :kbd:`Ctrl-O` now opens a file, instead of importing a CMO3.
* **UI** - Add Artwork and Import Artwork are standardized to one command, which imports and adds artwork to the open puppet.
* **UI** - Confirmation dialogs now have custom button names and actions, along with a new third button.
* **UI** - Clicking away from all text input fields now commits the change and ends text entry, so that it no longer eats other inputs.
* **UI** - The command palette now lists only the commands that apply to the area under the pointer.  For example, :guilabel:`Mirror UVs` no longer shows while a mesh is edited in the 2D Viewport.
* **UI** - The shortcut suggestions of the status bar now follow the area under the pointer.  This is the first version of this feature, and it will be improved.
* **UI** - The popup overlap picker now uses the name of the drawable, with the name of the part in parentheses.
* **UI** - Buttons now use the accent color when pressed.
* **UI** - Positions in the Properties area are now measured from the world axes, and the Origin fields place those axes from the bottom-left corner of the canvas.
* **UI** - Before the 2D cursor is placed, the 2D Cursor pivot now turns about the world origin, the same point that the cursor snaps already used, instead of the median of the selection.
* **UI** - Committing an edit now redraws only the areas and rows that show what changed.  Before, every area updated.
* **UV Editor** - Clicking inside a UV island in Object Mode now selects it even where its texture is transparent.  Where islands overlap, the one with visible art under the cursor still wins.
* **UV Editor** - Switching to another page or layer for the first time refits the camera, then remembers the camera position from there on.
* **UV Editor** - :guilabel:`Fit View` now also frames meshes that sit past the edge of the atlas page.
* **Texture Atlas** - :guilabel:`Repack Atlas` is now available on a CMO3 that was saved with :guilabel:`Show source artwork` turned on.
* **Packaging** - The application now defaults to a maximum of 50% of the system RAM.
* **Packaging** - The application starts Java with the options that keep newer versions of Java from warning about native libraries and memory access.
* **Import/Export** - CMO3 and MOC3 processing no longer blocks the application.  New, Save, and Open are blocked while an export finishes.
* **Parameters** - Clicking the name of a parameter now only opens or closes its range editor, and no longer selects the parameter.
* **Parameters** - In Edit Mode, the parameter sliders now show the rest pose, which matches the pose in Edit Mode.  The sliders return to their set positions after returning to Object Mode.
* **Keyform Sheet** - :guilabel:`Insert Key` and :guilabel:`Delete Key` in Edit Mode act at the rest pose shown in the viewport.
* **Sources** - Dropping art on a layer, or a layer on art, now expands that row to show what it is being dropped on.
* **Sources** - The list now has a vertical scroll bar.
* **Sources** - Checking whether artwork files are still on disk no longer runs on the UI thread.
* **Outliner, Parameters, Sources** - Dragging a row now redraws only the rows that the drag touches.

Fixed
-----

* **UI** - Escape closed the settings before the confirmation dialog.  It now closes the dialog first.
* **UI** - Unsaved changes were lost when opening a new puppet, because the check for unsaved changes was broken.
* **UI** - The state of an area (open branches, filters, and the texture choice of the UV Editor) no longer resets when switching workspace tabs.
* **UI** - Pressing Escape while rebinding a key would close the settings instead of only cancelling the rebind.
* **UI** - The clear button of the keybindings editor no longer sits underneath the scrollbar.
* **UI** - Double-clicking a workspace tab after reordering the tabs now renames the tab that was clicked, instead of the tab that used to be in that spot.
* **UI** - Keyboard shortcuts no longer stop working after an alert is dismissed with the mouse.
* **UI** - Changing the language no longer breaks pressing Escape to close the settings.
* **Source Artwork** - Artwork state is no longer shared between puppets by accident.
* **Format** - An artwork file with missing magic bytes is now read by the reader for its file extension.
* **Format** - PNG loading uses up to 50% less memory and is up to 50% faster.
* **Viewport** - Camera fitting now falls back to the bounds of the canvas when there are no drawables.
* **Viewport** - Changing an area between the UV Editor and the 2D Viewport no longer leaves the contents and the camera of the previous editor behind.
* **Outliner** - A :kbd:`Ctrl-Click` or :kbd:`Shift-Click` followed quickly by a plain click on the same row no longer opens rename.
* **Outliner** - Clicking the arrow of a branch during a search no longer changes its saved fold.
* **Outliner, Sources** - The hover preview of an art thumbnail no longer flickers and blocks clicks when there is not enough room to the left or right.  It now anchors to the pointer when it does not have enough room.
* **Outliner** - A selection made in the viewport is revealed again after picking a relation from a row, or after clicking the row that was already active.
* **Sources** - While a search is running, accepting a proposal or relinking manually now moves every art bound to the lost layer, and clicking a layer selects every drawable over it, instead of only the ones that the search lists.
* **Sources** - Accepting a proposal or dragging a layer onto art now binds with the same key strength (stable or by name) as picking from the relink list.
* **Sources** - Clicking a row or its arrow during a search no longer changes its saved fold.
* **Sources** - Dropping art on a layer that its file lists more than once now only opens the row that the art lands on.
* **Source Artwork** - :guilabel:`Show source artwork` no longer draws layers misshaped, misplaced, and cut off on a CMO3 whose drawables use the reduced resolution texture copies of Cubism.
* **Source Artwork** - Reloading or relinking a layer in a CMO3 whose drawables use the reduced resolution copies of Cubism now points them at the new art on export.  Cubism shows the reloaded layer instead of the stale copy.
* **Texture Atlas** - Rebuilding the atlas after a reload, :guilabel:`Replace Artwork`, added artwork, or a repack no longer smears stretched pixels around art that touches the edge of its layer.
* **Texture Atlas** - A CMO3 that was saved in Cubism with :guilabel:`Show source artwork` turned on now loads its texture atlas as the atlas pages, instead of loading every individual layer as an atlas page.
* **Viewport** - Meshes that reach past the edge of their texture no longer smear the edge pixels across the overhang in the atlas display, and clicking that overhang no longer selects the drawable.
* **Import** - A drawable, part, deformer, parameter, or parameter group that was saved with an empty name now shows its ID as its name.  This applies to CMO3, MOC3, and artwork imports, and it prevents a blank control that cannot be edited.
* **Export** - A CMO3 or MOC3 export that runs out of memory or fails now shows an alert, instead of a Java error that crashes the application.
* **Export** - Exporting a CMO3 from an imported MOC3 now uses up to 30% less memory, by reusing the textures in memory instead of decoding them again from the source.
* **Export** - Exporting a CMO3 from a CMO3 no longer changes the open puppet.
* **Export** - A CMO3 export of a CMO3 now includes artwork that was reloaded with new pixels at the same size and position, instead of keeping the old pixels without a notice.
* **Packaging** - JAR releases no longer print native access warnings on Java 24 and newer, and they run the Java 25 code paths of their libraries on Java 25 and newer.
* **Packaging** - The desktop entry of the Linux tarball now names the window class of Umamo, so that the desktop matches the running window to its menu entry and icon.
* **Parameters** - A parameter or group that is created while searching or filtering now shows, so that it can be named.
* **Parameters** - Clicking a group during a search no longer changes its saved fold.
* **Parameters** - Switching to Edit Mode during a slider drag now discards the drag.
* **Parameters** - A new, restored, or moved row at the top of the list is now fully visible.
* **Keyform Sheet** - Scrubbing a track or clicking a key in Edit Mode no longer changes the pose.
* **Keyform Sheet** - Clicking and dragging on an unselected key when there is an active selection now switches the selection.  Before, it selected the key after the drag finished, which caused strange interactions when several keys were selected.

0.3.0-dev
=========

Released on 2026-09-15.

Added
-----

* **Internationalization** - Initial 한국어 (Korean) translation.  Thank you to Nyaro for the translation.
* **Export** - Layered art preview thumbnails are now generated for CMO3 export.
* **Export** - A puppet that was imported from artwork (PSD, CLIP, or KRA) now writes its real layers and folders into the CMO3, instead of a synthesized stand-in, so the exported file reopens with the layer binding of every drawable intact.
* **Texture Authoring** - The UV Editor now has Object Mode.  Click a UV island to select the drawable that it belongs to, or box select several.  :kbd:`Alt-Click` selects through overlapping islands, in the same way as object selection in the 2D Viewport.
* **Texture Authoring** - A Texture Page selector in the header of the UV Editor pins the view to a specific atlas page, with its dimensions and mesh count shown, instead of always following the current selection.  New Next, Previous, and Follow Selection commands step through the pages from anywhere.
* **Texture Authoring** - The UV Editor can now show and edit the mapping of a drawable directly over its original source layer artwork, instead of only the packed atlas page.  A searchable :guilabel:`Find by Artwork` picker jumps to the drawable of a layer.  The cursor, the pivot mode, the snaps, and proportional editing all carry over to this view in the same way as on the atlas page.
* **Texture Authoring** - A new :guilabel:`Show source artwork` property switches the puppet between rendering from its packed texture atlas and rendering from the individual source layer of each drawable.  It is for checking the atlas mapping by eye before it is finalized.
* **Texture Authoring** - Turning on :guilabel:`Show source artwork` for a puppet whose artwork cannot be displayed (nothing can be recovered, or none of it decodes) now shows a notice, instead of silently showing from the atlas.
* **Texture Atlas** - A new :guilabel:`Repack Atlas` command repacks every used piece of source artwork onto fresh atlas pages with the packer of Umamo.  Art that cannot be packed (too large for a page, empty, or unreadable) cancels the whole repack, with a report that names each piece.
* **Texture Atlas** - Exporting a CMO3 from an imported MOC3 whose atlas was repacked should now write a fully consistent CMO3.  Repacked layers should now target the renumbered pages.
* **Texture Atlas** - Artwork that is placed on an atlas page can now be grabbed, rotated, and scaled directly in Object Mode of the UV Editor, in the same way as moving objects in the 2D Viewport.  Moving a piece of art carries every drawable that is mapped to it, and the page recomposes around the new arrangement.  Overlapping or off-page placements are flagged with a warning that is based on the painted pixels and the mesh coverage of the art, and not only on a bounding box.
* **Texture Atlas** - Placed artwork can now be pinned, to protect it from being moved.  Pin it with :guilabel:`Pin Art Placement` (:kbd:`P`) in Object Mode of the UV Editor, unpin it with :guilabel:`Unpin Art Placement` (:kbd:`Alt-P`), or use the :guilabel:`Pinned` checkbox in the Texture section of the Data tab.  Pinned art is left alone by a grab, rotate, or scale by hand, which refuses with a message if every selected tile is pinned.  It is also left alone by :guilabel:`Repack Atlas`, whose settings strip has a :guilabel:`Keep Pinned Tiles` option to override that for a single run.  The pinned-tile and warning highlight colors can be set in the :guilabel:`Colors` category of the settings.
* **Texture Atlas** - The options of :guilabel:`Repack Atlas` can now be adjusted after it runs, from a small settings strip in the corner of the viewport or the UV Editor (or with :kbd:`F9`).  They are :guilabel:`Max Page Size`, rotation, gutter, extrusion, :guilabel:`Alpha Threshold`, and the square, power-of-two, and shrink-to-fit flags.  The strip re-runs the repack instantly from where it started, instead of asking for the options in a dialog first.  Add Artwork, Reload, Match Automatically, and moving, rotating, and scaling placed artwork get the same adjustable strip for their own settings: :guilabel:`Alpha Threshold`, Birth Mesh Margin, Match Threshold, and the move, rotate, and scale amounts.
* **UI** - A new Operation Strip appears after the last operation in the focused 2D Viewport or UV Editor, to make adjustments.
* **Parameters** - New default seed parameters are applied when artwork is imported for the first time.
* **Source Artwork** - A new Sources area lists every artwork file behind a puppet.  It shows the layers of each file with a bound, bound-by-name, or unbound status as a traffic-light colored icon, the tiles and drawables under each bound layer, and an :guilabel:`Unbound Art` group for anything left over.  A filter shows Unbound, Missing, or Needs Review.
* **Source Artwork** - A new :menuselection:`File --> Import --> Artwork…` command opens a PSD, CLIP, or Krita (KRA) file, or a flat PNG, BMP, JPEG, WebP, or TIFF, straight in as an editable rig.
* **Source Artwork** - An automatic birth mesh is created for every new drawable on a fresh import.
* **Source Artwork** - The Reload button in the header of the Sources area re-reads every artwork file that is still on disk, and folds in what changed.  The tile of a matched layer gets the new pixels, an untouched area is re-cut from the new art, and a hand-edited mesh keeps its vertices and keeps sampling the same spot on the canvas.  A layer that went missing or was renamed is never silently dropped from the rig, but left alone and flagged for review.  A puppet that was imported from a CMO3 can still relink and reload from its own original layers when the source file is not at its recorded path or fails to read, by falling back to the layer images that are embedded in the CMO3.
* **Source Artwork** - Artwork files can now be watched for changes, to reload automatically or to notify you to reload.  See the :guilabel:`Import` category of the settings.
* **Source Artwork** - A new :guilabel:`Match Automatically` command scores every layer that went missing from a reload against the rest of the file, by name, folder, position, size, and pixel content, and proposes a match right on its row in the Sources area.

Changed
-------

* **Texture Atlas** - The place of each piece of source artwork on the atlas is now part of the puppet, instead of being derived again every time it is opened, so it can be edited, undone, and written back out.
* **MOC3 to CMO3 conversion** - The stand-in source puppet that is rebuilt from the atlas pages of a MOC3 now also opens and renders correctly in the official Cubism Editor, including when switching between its layered art and texture atlas display modes.  The export notice now describes what is still lost this way (the layers are baked atlas slices, not the original editable artwork), instead of claiming that the file would not render at all.
* **Source Artwork** - The relink and file action menus of the Sources area, and the :guilabel:`Find by Artwork` layer picker of the UV Editor, are rebuilt on the standard menu component of the application.  They gain grouped section headings and a searchable filter for long lists.

Fixed
-----

* **UV Editor** - Committing an edit could report vertices that nobody moved as changed, because the display round trip was not bit-exact.  This triggered spurious weld divergence warnings on mappings that were never touched.
* **MOC3 to CMO3 conversion** - Reimported drawables were bound to a duplicate of the atlas page resource instead of the shared one that the editor itself writes.  This made every one of them look never packed and draw the wrong crop in the source layer view.
* **File** - Opening a puppet while another was already open could, for one frame, pair the new puppet with the editing session of the previous one.  An export, the File menu, or the atlas page resolver could briefly act on stale data.
* **Texture Atlas** - :guilabel:`Repack Atlas` could apply a stale pack if a mesh was edited while the repack was still computing.  It now cancels instead.
* **UI** - Keyboard shortcuts could stop responding after using a dropdown chip, a checkbox, a number field, or a section header that then disappeared from the screen while it still held focus.  These now release focus back to the application.
* **CMO3 Export** - The parameters of a puppet that was imported from artwork were not placed in the parameter group hierarchy of the export.  Any part, drawable, or deformer with no authored keyforms at all was exported with a missing keyform grid.  The official Cubism Editor refuses to open both.  Both are now written in the way that the editor expects.
* **CMO3 Export** - The reloaded or newly added artwork of a puppet that came from a CMO3 kept showing the old pixels in the layered art view of the editor, even after the texture atlas had picked up the new art.  It is now also written into the retained layer tree of the puppet, so that both display modes match.

0.2.1-dev
=========

Released on 2026-08-11.

Added
-----

* **Diagnostic CLI** - A new command line tool (the ``cli`` module) has ``dump``, ``convert``, ``diff``, and ``extract`` commands for inspecting CMO3 and MOC3 files.  See :doc:`/command_line/index`.
* **MOC3 export** - A new Export Options dialog chooses the granularity of the MOC3 export.
* **History** - The number of history steps is now configurable.
* **Area Header Controls** - Controls in area headers now overflow into a "..." popup instead of disappearing.

Changed
-------

* **CMO3** - CMO3 import and export are now at beta level.  Many bugs were corrected, especially on the export side.
* **MOC3 to CMO3 conversion** - Converting an imported MOC3 to a CMO3 export is now at alpha level.  Texture atlases are automatically cut up into source artwork layers, and the CMO3 that is produced now displays properly in the Cubism Editor.  A cut up texture atlas will not have the quality of the original layered artwork, but this makes it easier to reconcile the source artwork layers by hand, and it gives a functional CMO3.
* **Import** - Deformers that are imported from a MOC3, which never have a display name in the MOC3, are now labeled with the drawable that they deform when that is unambiguous (for example "Warp40 (ArtMesh5)"), instead of the raw identifier.
* **Export** - Export notices, the report that is shown after an import or an export finishes, are now localized instead of always appearing in English.
* **UI** - The pointer is now tracked across all hovered areas, and the old active area ID was removed.  This fixes much of the shortcut fighting between areas.
* **Outliner** - After searching and selecting an item in a collapsed branch, the branch is now expanded when the search term is cleared.
* **Viewport** - The HUD overlay of the 2D Viewport and the UV Editor now shows the part, drawable, and deformer name in the upper left.

Fixed
-----

* **Parts** - Switching the composite of a part from isolated to anything else stops rendering composite effects.  Umamo was first meant to let the opacity of a part cascade down to its drawables, to make it quick to change the opacity of all of them.  Reconciling that with the behavior of Cubism would create too many problems.
* **MOC3 export** - Identifiers were deduplicated before they were truncated, so a truncated identifier could become a duplicate again.  They are now truncated, then deduplicated, and written correctly into the MOC3 and the sidecars.
* **MOC3 export** - Blend shape deltas under a deformer chain were computed in the wrong point space, looking up the space of the entity itself instead of its parent.  This produced incorrect deltas for any blend shape nested under a deformer.
* **MOC3 export** - Export no longer silently overwrites sidecar files (textures, ``model3.json``, ``cdi3.json``, and the rest) that already exist at the destination.  It now warns and lists every file that would be overwritten, before you confirm.
* **Windows** - Cancelling a window resize no longer leaves the contents of the window stuck at the wrong size until the next resize.  This works around AWT not sending a resize event when a resize is cancelled.
* **Accessibility** - Various semantics and content descriptions were fixed, and visual tooltips were added.

0.2.0-dev
=========

Released on 2026-08-03.

Added
-----

* **CMO3 export** - Alpha level support for writing CMO3 files that comply with Cubism 5.4.
* **MOC3 to CMO3 conversion** - Development level support for writing Cubism 5.4 CMO3 files that were converted from a MOC3.  Source artwork reconciliation is not implemented yet, so the converted files do not display textures in the official Cubism Editor.
* **Keyform Sheet** - A new area for editing the key forms and blend shapes of all keyable properties.
* **Runtime Target** - The :guilabel:`Runtime Target` of the puppet can now be selected, including Ayagami and Cubism 3.0 through 5.4.  Selecting a target automatically hides the features of the UI that are not available for that runtime.  See :doc:`/files/runtime_targets`.
* **UI** - A context menu (Cut, Copy, Paste, and Select All) on text input fields throughout the UI.  It replaces the built-in Compose menu, which was blocking some context menus.
* **Viewport** - Super sampling options to toggle off for performance improvements, in the viewport rendering settings.

Changed
-------

* **Properties** - The Properties area is expanded and updated for the Keyform Sheet.  Missing properties are implemented, and hovering over a property and pressing a shortcut now keys it.

Fixed
-----

* **UI** - Dragging the splitter gutter between two areas no longer lags and fails to work on slow systems.  This was caused by how the movement input was accumulated.
* **UI** - Dragging the splitter gutter between two areas now writes the layout settings only after a short delay.

0.1.0-dev
=========

Released on 2026-07-27.

Added
-----

* **Properties** - A new editable, tabbed editor (now the Puppet, Object, and Data tabs) replaces the old read-only Inspector.  A search in its header filters down to the matching rows and switches tabs automatically.  Many more properties of a puppet can now be edited, such as blend modes, alpha modes, and compositing.
* **Logs** - A new editor shows the diagnostic output, color-coded by severity, with :guilabel:`Copy to Clipboard` and :guilabel:`Export to File…` actions.
* **Tagged releases** - Each tagged version now publishes desktop downloads for ``linux-x64``, ``linux-arm64``, ``windows-x64``, ``macos-arm64``, and ``macos-x64``.  Each is a self-contained application image with a bundled JRE, plus a runnable uber JAR per target.  They are unsigned, with no installer and no automatic update yet.

Changed
-------

* **Rendering** - Composite (part and group) rendering is faster.  An isolated part with a blend that is pose-identity Normal/Over over an all Normal/Over subtree now draws inline instead of through its own offscreen layer, and the clear, snapshot, and draw of each composite layer is limited to the posed bounds of its subtree instead of the full viewport.
* **History** - The undo history entries for Grab, Scale, and Rotate gestures are now labeled per domain and per operation (for example "Scale Vertices", "Rotate UVs", and "Scale Objects"), instead of collapsing to a generic "Move..." label no matter what happened.
* **Blend Modes** - The legacy "Add (Before 5.3)" and "Multiply (Before 5.3)" blend modes are relabeled "(Legacy)" and sorted to the bottom of the blend mode picker.  Their properties no longer show the Alpha Blend field, which never applied to them.  They might be renamed again in the future.

Fixed
-----

* **Deformers** - Deformer opacity and multiply and screen color keyforms are now applied and cascade down the deformer hierarchy.  Keying the opacity of a deformer to show or hide a subtree, or its tint color to color a group, animates correctly instead of being ignored.
* **CMO3 Import** - CMO3 artwork that was not packed into a texture atlas rendered enlarged with its outer margin clipped, because its UVs were not remapped through the logical frame transform of the image.
* **Blend Modes** - The legacy Add and Multiply blend modes rendered with incorrect, non-premultiplied math whenever Alpha Blend was set to anything other than Over.
* **Blend Modes** - The Out alpha blend mode cut a hole in the wrong layer (the source instead of the destination), which inverted the intended silhouette effect.
* **Blend Modes** - Extended blend modes (Multiply, Screen, Overlay, and so on) were mis-blended under Conjoint and Disjoint alpha blending, because the blend mix weight ignored the selected alpha mode.  Unpremultiplied colors are now also clamped to avoid out of range artifacts.
* **MOC3 Import** - The multiply and screen tint keyforms of imported drawables were silently dropped when the rest mesh geometry was rebased to canvas space.

Pre-release (July 2026)
=======================

Changes between 2026-07-14 and 2026-07-20, before the first tagged release.

Added
-----

* **Source-art formats** - Readers for BMP, JPEG, PNG, TIFF, and WebP, alongside the existing PSD, CLIP, and KRA support.  This broadens which art files Umamo can ingest.
* **Alpha Shape Analysis** - A pass that traces and simplifies the silhouette of the alpha channel of a layer.  This is early groundwork toward automatic mesh generation from source art.
* **MOC3 Import** - Umamo can now load existing MOC3 runtime files directly, not only CMO3 editor projects, and converts them into an editable puppet.
* **Blend Shapes** - Corrective blend shapes are implemented end to end: decoding and encoding in the MOC3 format, CPU and GPU evaluation, and rendering, matching the behavior of Cubism.
* **Offscreen Rendering** - Parts can now render to an offscreen buffer and be composited with correct opacity and blend modes across nested groups.  This matches the part-level offscreen drawing feature of Cubism in the viewport.
* **UI** - The active and selected objects are now highlighted in a distinct color in the Outliner and the viewport.
* **UV Editor** - A Snap pie menu for the UV Editor.

Changed
-------

* **Outliner** - The row striping now fills top to bottom consistently.

Fixed
-----

* **MOC3 Import** - Incorrect rotation deformer scaling.
* **CMO3** - Several read and write round-trip issues.
* **MacOS** - A crash and blank viewport caused by an incorrect GLFW library binding.  This was a community contribution from Giodotblue.

.. seealso::

	* :doc:`/getting_started/updating`
	* :doc:`/about/introduction`
