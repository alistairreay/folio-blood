# What of the original is here

This goes through [Folio](https://github.com/omacom/folio) feature by feature, as of its commit
`e01caf3`: its README, the help (`HelpOverlay.qml`), every QML file and class, and `docs/`. For each it says
where this port has it, and how anyone knows that it works.

**State**

- **works**: it does what the original does, and that was checked in the way the last column names.
- **works, but**: the same, with a difference that is named.
- **written**: the code is there, and was only checked against a stand-in, or not at all.
- **differs**: it is otherwise on purpose; see [below](#differs-on-purpose).
- **missing**: it isn't there.

**How it was checked**

- *test* names a test that `blood test` runs, on real files or on a window's own event handling.
- *scene* names a scene of `tools/check`: the built program in a headless Sway, played with keys and pointer,
  after which the files are looked at.
- *beside* means that the original (built with Qt 6.12.1, drawing in software) and this port were given the same
  folder and the same keys and clicks in the same session, and their two pictures compared. "The same" there
  means that they show the same things in the same places. The edges of letters and icons differ by shades.
- *for real* means that this port was used with the service itself, not with a stand-in: GVfs 1.54.4 with OpenSSH and
  Samba on the same machine, UDisks 2.10.1, and mako for notifications. The drives were files on loop devices, which
  something between UDisks and the port made look like USB sticks.

None of this was done on a real GPU, a real touch screen, Hyprland or an ARM device. Only scrolling was
measured on a third iPad, with its GPU: see
[what nobody has seen](#what-nobody-has-seen).

## Windows and views

| Feature | In the original | Here | State | Checked |
| --- | --- | --- | --- | --- |
| Columns, with the folders above, the one inside the selected folder, and the details | `FolderColumns.qml` | `pane`, `lists`, `beside` | works | tests "columns begin at a place and grow from there", "clicks in the columns beside the folder go there"; beside |
| A place picked in the sidebar is the first column; the way to it is there to scroll back | `FolderColumns.startAt` | `pane.begin_at` | works | test "columns begin at a place and grow from there" |
| Empty space beside the last column: a click does nothing, two go in | `FolderColumns.qml` | `hand` | works | test "beside the last column nothing happens, but for the second of two clicks" |
| List that opens folders in place, as a tree | `FolderList.qml` | `folder`, `rows` | works | test "a list opens folders in place"; beside |
| Date, then size, step aside in a narrow window | `FileRow.qml` | `rows` | works | beside, with a preview open |
| Grid with pictures, pages and drawn stand-ins; discs, badges, waves | `FolderGrid.qml`, `FileTile.qml` | `tiles` | works | tests "lines end where words do", "read from the right, a tile has its badge on the other side"; beside, in English and Hebrew |
| Views on Ctrl+1/2/3 and a button, remembered | `ViewButtons.qml`, `Main.qml` | `hand`, `settings` | works | test "settings are read and written as the original does"; beside, started with each |
| Tiles and rows in steps: Ctrl+=, Ctrl+-, Ctrl+0, Ctrl+scroll | `FolderPane.qml` | `pane`, `hand` | works | tests "files grow and shrink in steps", "what is selected, and the way to it, stay in sight when files or letters grow"; beside |
| Sorting by name, kind, newest, oldest, size; folders first; one order for each folder in all windows | `SortMenu.qml`, `foldermodel` | `listing`, `folder`, `settings` | works | tests "a folder is read, told apart and sorted", "Ctrl+S goes through the orders and says which"; beside |
| Names sort as the language's alphabet does | `foldermodel.cpp` (ICU) | `order` | works, but | test "names sort as in a dictionary". Chinese isn't sorted by pinyin |
| Hidden files on Ctrl+H | `FolderPane.qml` | `folder` | works | beside |
| Several windows in one process, Ctrl+N; Ctrl+W closes a half | `windows.cpp` | `app` | works | scenes clipboard, dragging |
| A window split in two, Ctrl+Alt+N; each half with its own folder, history, size and keys | `Main.qml` | `front`, `hand` | works | test "each half has keys, history and size of its own"; beside |
| Size on opening, least size; dialogs 875×600 | `Main.qml` | `app` | works | beside; the dialog's size by reading |
| Contents hidden until the size is settled, then faded in | `Main.qml` | | differs | |
| Lists follow what changes on disk | `pathwatch.cpp` | `watch`, `app` | works | test "a folder keeps its place while files come and go"; tried live |
| The terminal key of Omarchy opens where the window is | `Main.qml` | `deeds` | works | the folder of both processes was compared |
| The first launch, without any settings | `Main.qml` | `settings` | works | beside |

## Moving, selecting, finding

| Feature | In the original | Here | State | Checked |
| --- | --- | --- | --- | --- |
| Arrows, Home, End, Page Up and Down; with Shift a range, with Ctrl without selecting, Ctrl+Space | `Selecting.qml` | `hand`, `folder` | works | tests "arrow keys select, and with Ctrl only go there", "a grid is walked in both directions", "pages are as long as the list is high", "without a cursor only the keys that lead on make one"; beside |
| Clicks with Shift, Ctrl and Alt; empty space lets go | `Selecting.qml` | `hand` | works | tests "clicks select, and two open", "clicks and arrow keys select as they do elsewhere" |
| A rectangle drawn over files, in list, grid and columns | `Band.qml` | `hand` | works | test "a frame selects what it touches"; beside |
| Into a folder and back, up, home; history; the pointer's thumb buttons | `backend.cpp`, `FolderPane.qml` | `history`, `hand` | works | test "going back leaves the cursor on the folder one was in"; the thumb button beside |
| Going up lands on the folder one was in; what was made, pasted or renamed is selected | `FolderPane.qml` | `pane` | works | tests "going back leaves the cursor on the folder one was in", "what was renamed or read again keeps the cursor and what is selected"; beside |
| Path bar: crumbs, typing a path, Tab completes, what doesn't exist is said | `PathBar.qml` | `bar`, `field` | works | tests "a path can be typed", "the crumbs go up, the last one takes a path"; beside |
| Letters narrow the folder | `PathBar.narrowBy` | `pane` | works | test "letters narrow the folder"; beside |
| `/` searches below, `ext:jpg,png` by ending; waits for the last letter; spinner | `PathBar.qml`, `foldermodel` | `listing`, `pane` | works | tests "a search finds names in every folder below", "a search waits for the last letter"; beside |
| Tab and Shift+Tab: sidebar, halves, details, a dialog's bar | `Main.moveKeyboard` | `hand` | works | scene details; beside |
| Help on `?`, in as many columns as fit | `HelpOverlay.qml` | `popup` | works | test "groups are spread over columns as evenly as they can be"; beside, in English and German |
| Names of buttons after a moment | `FolioToolTip.qml` | `tips` | works | test "a button says what it is for after a moment"; beside |
| Hover only after the pointer, frame of the cursor only after keys | `inputmode.cpp` | `hand` | works | beside |
| Scrolling: touchpad, wheel that glides, flicks that coast | `kineticscroll.cpp` | `scroll` | works, but | tests "a flick goes on as fast as the fingers were", "a wheel glides, and notches add up", "speeds come from the last moments, across the end of the device's clock too", "fingers that moved both ways throw the columns and the list"; how it feels, nobody knows. A wheel's click moves 96 pixels in 110 ms, as the original's source has it; with Qt 6.12 on Wayland the original moves 72 in about 300 ms |
| Scroll bars, shown while something moves or the pointer is on them | `FolioScrollBar.qml` | `rows`, `front`, `hand`, `viewer` | works | tests "a scroll bar shows while its list moves or the pointer is on it, and takes what is pressed there", "the keys have a scroll bar that can be taken", "a preview's scroll bar shows while it moves or the pointer is there, and takes what is pressed"; beside |
| Fingers | Qt's defaults | `hand` | differs | tests with made-up touches: "a finger throws a list as fast as it was, …"; see also [touch mode](#touch-mode) |

## Sidebar

| Feature | In the original | Here | State | Checked |
| --- | --- | --- | --- | --- |
| Every folder in home, with icons for the known ones; hide and show again; rename; trash | `places.cpp`, `PlaceMenu.qml` | `places`, `menus` | works | test "home lists its folders by name, but for those that are hidden"; beside |
| Pins: Ctrl+P, by dropping, reordered, renamed along; taken over from GTK once | `places.cpp` | `places`, `side` | works | tests "pins are kept in Folio's own file, after GTK's were taken over", "pins move, and follow their folders"; scene dragging; beside |
| Recents, of its own, begun with the desktop's; cleared from its menu | `backend`, `RecentMenu.qml` | `recent` | works, but | test "files used lately are taken over once, kept in order, and forgotten when cleared"; beside, when empty. Entries whose file is gone stay in the file, and aren't shown |
| Trash, with Empty Trash above it | `FolderPane.qml` | `trash` | works | scene trash; beside |
| Drives: mounted and not, free space, mount, unmount, eject | `places.cpp`, `DriveMenu.qml` | `drives`, `disks` | works, but | for real: mounted and ejected; tests "drives are let go of step by step, and never the wrong one", "file systems are mounted only if they are the ones picked". If a drive is pulled out while it is shown, the path bar has its full path. No USB hardware, and no encrypted drive |
| Formatting drives and burning images, and all that keeps the wrong disk safe | `disks.cpp`, `FormatDialog.qml` | `disks`, `drives` | works | for real: formatted as exFAT, FAT32 and ext4, and an image burned and compared byte by byte; tests "formatting erases only the disk that was picked", "the computer's own disks are never erased", "an image is written whole, and the disk let go of". No USB hardware, and no drive was pulled out during a burn |
| Other machines through GVfs; passwords, unknown keys | `mounter.cpp`, `MountPrompt.qml` | `mounter` | works, but | for real, with SSH and Samba: an unknown and a changed key, a wrong password, login by key, as a guest, with a domain, cancelled, the connection lost, 400 MB there and back; test "an address is mounted unless it is already, and questions go to the window"; the message without GVfs beside. Escape at the question about a key says nothing, where the original says "Login dialog cancelled". In a split window the dialog covers the whole window |
| Sections, marks and views of plugins | `plugins.cpp`, `Sidebar.qml` | `plugins`, `side` | works | tests "plugins fill their sections, marks and views", "a section can show what was opened last" |
| Keyboard in the sidebar; menus on Alt+Return | `Sidebar.qml` | `hand` | works | test "a click in the sidebar leaves the keyboard where it is, a key takes it to the files"; beside |

## Working with files

| Feature | In the original | Here | State | Checked |
| --- | --- | --- | --- | --- |
| Copy, cut, paste, also with other programs and after the window closed | `fileops.cpp` | `ops`, `desk`, `deeds` | works | test "the clipboard's formats"; scene clipboard |
| Copy the path as text | `fileops.cpp` | `deeds` | works | beside: the key, and the text pasted |
| Nothing is overwritten: Replace, Skip, Keep Both, Merge, for one or all | `ClashDialog.qml` | `transfer`, `popup` | works | tests "each clash is asked about before anything is copied", "replacing sends the old one to the trash", "a rename replaces nothing"; scene clashes; beside |
| Moving between drives, keeping times, permissions, links | `fileops.cpp` | `transfer` | works | tests "a move to another drive keeps times, and links as links", "a copy is what its original is" |
| Rename, with the name marked up to its ending; new folder; duplicate | `RenameDialog.qml` | `popup`, `ops` | works | scene names_and_undo; beside |
| Trash and restore, by the desktop's rules, on every drive | `fileops.cpp` | `trash` | works | tests "trashed items know where and when they were", "restoring overwrites nothing, and emptying leaves what is on its way"; scene trash; beside |
| Delete for good after a question; Shift turns Trash into Delete | `ConfirmDialog.qml`, `FolioMenu.qml` | `popup`, `ops` | works | tests "deleting for good goes nowhere near the trash, nor through links", "Shift turns Trash into Delete, but not the Shift that opened the menu"; scene trash; beside |
| Undo and redo, refused if things changed since | `fileops.cpp` | `ops` | works, but | eight tests, from "undo and redo take back renaming, moving and trashing" on; scene names_and_undo. Undo also compares when a file was made |
| Work off the window's thread; one after the other; said after a second, with how far it is; the queue; Escape and Shift+Escape | `FolderPane.qml` | `ops`, `deeds`, `front` | works | tests "copies and moves wait their turn", "a stop is for the work under way only"; beside, with one, two and five waiting, and stopped |
| Goes on when its window is closed | `fileops.deleteWhenDone` | `app` | works | scene working_when_closed |
| Problems said in the window | `FolderPane.qml` | `front` | works, but | beside. Lists of names are joined with ", "; reasons for a failed trashing are the system's words, in English; problems while unpacking are told at the end |
| Compress and extract, any clash asked | `fileops.cpp` (bsdtar) | `archive` | works | tests "items are packed beside themselves", "archives are unpacked beside themselves", "an archive that can't be unpacked leaves nothing", "what is unpacked asks before it takes a name"; scene archives |
| Make Executable | `FileMenu.qml` | `ops` | works | test "files can be made to run, and nothing else" |
| Dragging within a window, to another, to and from other programs; Ctrl and Shift; a hint | `FileDrag.qml`, `FolderDrop.qml`, `ItemDrop.qml` | `drag`, `drops` | works | seven tests in `drag`; scene dragging; hint and pin box beside. With programs of others only by reading |
| Folders spring open under held files | `SpringOpen.qml` | `drag` | works | test "a folder springs open under files that stay"; scene dragging |

## Menus, programs, dialogs

| Feature | In the original | Here | State | Checked |
| --- | --- | --- | --- | --- |
| Menu for files, folders, several, empty space, the trash | `FileMenu.qml` | `menus` | works | test "the menu for a file opens once the right button is up, …"; beside for each |
| Open With, the default marked, Other Application… with typing | `OpenWithDialog.qml`, `fileops` | `apps`, `popup` | works, but | tests "apps for a type, all apps, the editor's name, opening and choosing", "programs are found by typing, and Return takes the one that is marked", "many programs scroll under a wheel and under fingers"; beside. The list of programs moves by whole rows, and its bar always shows and can't be taken |
| Open Terminal Here | `backend.cpp` | `apps` | works | beside, with a stand-in for `xdg-terminal-exec`: the same folder and arguments |
| Share, with what plugins add | `FileMenu.qml` | `menus`, `plugins` | works | test "menus have the actions for what is selected" |
| Menus and dialogs from the keyboard; Tab stays inside | `FolioMenu.qml`, `FolioDialog.qml` | `popup` | works, but | tests "arrows go round in a menu, past lines and what is off", "a question starts on its answer, but on Cancel before it erases"; beside. A dialog has the whole window; in the original the other half of a split one can be used meanwhile |
| Text fields: marking, words, clipboard, undo | Qt's `TextField` | `field` | works | test "a field is edited with the usual keys"; beside |
| Menu of a text field on the right button (Undo, Redo, Cut, Copy, Paste, Delete, Select All) | Qt's `TextField`, in `PlainField.qml` | `field`, `menus` | works | tests "the right button opens a field's menu, …", "the menu of a field offers only what would do something"; played with the real clipboard; beside. In the original it ends writing a path; here the path stays open. A finger that rests opens it too |

## Details and previews

| Feature | In the original | Here | State | Checked |
| --- | --- | --- | --- | --- |
| Details beside the columns: picture, kind, size, dates, permissions, where a link goes, free space | `PreviewPane.qml` | `details`, `beside` | works | tests "a file tells what it is", "what is said of the selected file", "permissions are written as ls does"; beside for text, picture, film, archive |
| Opens with: picks the program for a type | `PreviewPane.qml` | `beside`, `apps` | works | scene details; beside |
| The button: Open with …, Extract, Restore | `PreviewPane.qml` | `beside` | works | beside for all three |
| Sharp pictures, those beside read ahead | `PreviewPane.qml` | `details`, `thumbs` | works | tests "sharp pictures are kept until the file changes", "what is said of the selected file" |
| What plugins say about a file | `plugins.cpp` | `plugins` | works | test "plugins are asked once about a file, and again when it may have changed" |
| Preview on Space, in a process of its own, which steps along with the window | `previewer.cpp` | `follow`, `preview`, `previewing` | works | tests "the preview and its pane go together", "arrows wait for Folio's step"; scene previews; beside |
| Pictures: fitted, zoomed, dragged, double click; ones that move | `PreviewWindow.qml` | `viewer`, `animation`, `pixmap` | works | tests "pictures fit the window, and are zoomed and dragged", "pictures move", "old kinds of pictures are read"; beside |
| Drawings (SVG) | Qt SVG | `thumbs`, `cairo` | works, but | beside. Those with text or filters need librsvg, else an icon stands in |
| Films and sound: K, Shift+arrows, bar, title and artist | `MediaPreview.qml` | `media` | works, but | tests "films and sound play, pause, jump and end", "films and sound are played by keys and the pointer"; sound beside, films only here, since Qt can't show them in software. Needs FFmpeg 6 to 9; ALSA's default output only; HDR isn't adapted |
| PDFs: pages, zoom, text to mark and copy | `PdfPreview.qml` | `pdf`, `pages` | works, but | tests "pages are drawn and their text is selected", "pages are as wide as fits, and one is turned at a time"; seen here only, the original here had no Qt PDF. Needs poppler-glib |
| Text and Markdown, to mark and copy | `PreviewWindow.qml` | `paper`, `markdown` | works, but | tests "text is selected with the pointer, and copied", "Markdown has its lists, links and tables"; scene preview_alone; beside. HTML in Markdown is shown without its tags, pictures as their description; space between blocks differs a little |
| Names in archives; what a folder holds; the largest thumbnail for all else | `PreviewWindow.qml` | `preview`, `viewer` | works | tests "archives tell their names", "each type has its view"; beside |
| `folio preview` with its options; its help | `main.cpp` | `previewing` | works | test "the options of a preview"; scene preview_alone; beside |
| Which package to install when something is missing | `PreviewWindow.qml` | `viewer` | differs | other libraries, so other words |
| Thumbnails in the shared cache; thumbnailers; failures remembered; nothing made before it is seen | `thumbnails.cpp` | `thumbs` | works | six tests in `thumbs`; beside |
| Types by name and content | `QMimeDatabase` | `mime` | works | test "types by name, content and both, as Qt tells them" |

## For other programs

| Feature | In the original | Here | State | Checked |
| --- | --- | --- | --- | --- |
| Open and save dialogs through xdg-desktop-portal: files, several, folders, names, filters, Replace? | `chooser.cpp`, `ChooserBar.qml` | `chooser`, `dialogs`, `asking`, `foot` | works | five tests in `chooser`, two in `asking`; scene dialogs, which calls it as the portal does; beside: open, filters, save, replace. The portal itself wasn't in between |
| The dialog knows the window that asked | `foreignparent.cpp` | `chooser`, `wayland` | written | test "the asking window is known by its handle". X11 windows are ignored, as in the original |
| A program's own choices in a dialog | not supported | not supported | the same | |
| `org.freedesktop.FileManager1`: shows files and folders | `filemanager1.cpp` | `notify`, `app` | works | test "others have folders and files shown"; scene shown_for_others |
| Notifications, whose click goes to their window | `notifications.cpp` | `notify` | works | for real, with mako on Sway; test "a click reaches who sent the notification, once" |
| Command line: a path, a URI, `chooser`, `preview`, `--help` | `main.cpp` | `main` | works | test "the command line is understood as the original does". Qt's own options, such as `-platform`, aren't known. More here: `--version`, `--renderer`, `--bench` |
| Desktop files, portal and D-Bus services, icon | `share/`, `CMakeLists.txt` | `share/`, `pkgbuild/` | works | the same files byte for byte; the package's contents were looked at |

## Plugins

| Feature | In the original | Here | State | Checked |
| --- | --- | --- | --- | --- |
| Everything in `docs/plugins.md`: manifests, sections, marks, views, actions, targets, details, polling, translations | `plugins.cpp` | `manifest`, `plugins` | works | five tests in `manifest`, ten in `plugins`. `docs/plugins.md` is the original's, word for word |
| What isn't run: files that others may change, links out of the folder, floods, commands that hang | `plugins.cpp` | `manifest`, `plugins`, `child` | works | tests "only a plugin's own files and the system's are run or drawn", "a command that floods is held to little memory", "a command runs in its plugin's folder, and ends whole" |
| Dropbox, LocalSend, Tailscale, Transcode | `plugins/` | `share/folio/plugins` | written | the same files byte for byte; test "the plugins that come with Folio work", with stand-ins for the programs they call |

## Looks and languages

| Feature | In the original | Here | State | Checked |
| --- | --- | --- | --- | --- |
| Omarchy's colours, light and dark, followed live | `theme.cpp` | `theme`, `looks` | works | test "colours come from Omarchy's file"; beside with two themes; changed while running |
| Text size and font, followed live | `theme.cpp` | `theme`, `looks`, `ink` | works | test "the size of text comes from the shell's settings"; beside at 12 and 18; changed while running. The fonts of the last start are used at first, and checked after the first frame. Where Omarchy sets no size, text is as large as it was designed; the original asks Qt's desktop plugin |
| Round corners as Hyprland has them | `theme.cpp` | `looks` | works | beside, with a stand-in that answers as Hyprland does: menus and dialogs. The original can't round pictures in software, so those were seen here only |
| 50 catalogs of languages: texts, plurals, dates, numbers, digits; followed live | `translator.cpp`, `src/i18n` | `words`, `share/folio/i18n`, `formats` | works | the same catalogs byte for byte; tests in `words`; beside in Arabic, Persian, German and Japanese; changed while running. Of 417 sentences, 10 are never said here: Qt's own errors and missing packages |
| From the right to the left | `LayoutMirroring` | all that draws | works, but | test "read from the right, columns go on to the left"; beside in Arabic: list, columns, grid, menu. See the grid's badges above |
| Scripts, ligatures, emoji, fonts that vary | Qt, HarfBuzz | `shaping`, `ligatures`, `ink` | works | beside with Arabic, Devanagari and Japanese names |
| Screens with 1.5 pixels to the unit | Qt | `wayland`, `ink` | works | changed while running, in Sway |
| Names of controls for screen readers | `Accessible` in seven QML files | `told`, `access` | works | read, pressed and written through libatspi, beside what the original's own tree says: window, menu, dialogs, previews. Tests in `access` and `popup_tests`. Never tried with Orca itself. Files and scroll bars are not told: the original does not tell files either |
| X11 | through Qt | | differs | Wayland only |

## Touch mode

Folio has none. This is that of `folio-touch`, the Folio of Omarchy A
([OrchardLinux/folio](https://github.com/OrchardLinux/folio), branch `touch-mode`, commit `f791569`), which changed an
older Folio of November 2026. *Beside* means beside that one here, at 1024×768, 768×1024 and 400×800, with the same
made-up fingers for both. The scene picking plays a part of it in a real window.

| Feature | In `folio-touch` | Here | State | Checked |
| --- | --- | --- | --- | --- |
| On with a touchscreen, or by `touch=on` and `touch=off`; else nothing is different | `touch.cpp` | `touch`, `app` | works | test "touch mode follows the setting, then the hardware"; pictures of the window without it are the same as before, but for one fault that was put right |
| Three layouts by width; a split goes where it doesn't fit | `Main.qml` | `touch`, `front` | works | tests "the window is laid out by its width", "a split goes where there is no room for it"; beside |
| The sidebar over the files, by its button or from the edge; a phone's first screen | `Main.qml`, `Sidebar.qml` | `drawer`, `side` | works | tests "the sidebar follows a finger from the edge", "a phone at home begins with the places"; beside |
| The bar's buttons, More, crumbs that fit, Cancel, folders to complete a path | `PathBar.qml` | `bar`, `menus` | works, but | tests "crumbs that don't fit are behind the dots", "a path is written and completed by taps", "the buttons in the bar do what keys do"; beside. Buttons are where today's Folio has them, see below |
| Taps, larger rows and tiles, columns that divide the width, results with their folder below | `FileRow.qml`, `FileTile.qml`, `Folder*.qml` | `picking`, `rows`, `tiles`, `pane` | works | tests in `picking_tests`; beside |
| Select mode: boxes, sweeping over them, the actions at the foot | `Selecting.qml`, `SelectBar.qml` | `picking` | works | tests in `picking_tests`; scene picking; beside. Share was only opened, with a stand-in |
| Paste Here | `PasteBar.qml` | `picking`, `deeds` | works | tests in `picking_tests`; scene picking; beside |
| A lifted file: its menu beside it, dragging, what letting go does, folders that open, edges that scroll | `TouchLift.qml`, `FolderDrop.qml` | `lifted`, `popup` | works, but | eleven tests in `lifted_tests`; "a finger lifts a file, closes its menu with a tap, and moves it to another folder"; beside. It rests for 500 ms, there 800 |
| The details over the files, with Preview | `DetailsSheet.qml`, `PreviewPane.qml` | `sheet`, `details` | works | tests in `sheet_tests`; beside |
| Menus, dialogs, fields and help for fingers, down to 320×320 | `FolioMenu.qml`, … | `popup`, `asking`, `foot` | works | tests in `sheet_tests`; beside; seen at 320×320 |
| The preview: swipes, two fingers, the whole of a small screen | `PreviewWindow.qml` | `viewer`, `previewing` | works | test "in touch mode a finger sweeps through the files, and closes what doesn't scroll"; beside at 400×800 |
| The texts it adds | `en.json` | `en.json` | the same | in English only, there and here |

What is otherwise than there:

- Where Folio changed since, today's design stays: view and sorting are chosen under the sidebar where there is one, there is
  a Forward button, the details list when a file was made and its permissions, and menus have Open With and Make Executable.
- A folder's name that is too long for the bar is shortened in its middle, so that what is behind "…" stays in reach.
- Escape closes what lies over the files. In a narrow half of a split window the buttons are in More.
- With files from several drives the hint says that some are moved and others copied.
- A finger that drags doesn't take files to other windows, there or here. A mouse does.

Not known: how any of it feels with real fingers; dragging inside a file dialog, in a split window or from the right to
the left; and whether Cancel on Paste Here empties the clipboard of another program with a finger: Sway refused that
with the made-up ones, which carry no serial number of their own.

## Differs on purpose

- **Fingers**, without touch mode. In the original a tap opens the menu, and a swipe doesn't scroll a list. Here a tap opens or marks, a
  swipe scrolls, and a finger that rests opens the menu; moving on from there drags.
- **The first frame** is the finished window. The original keeps it empty for up to 150 ms and fades it in.
- **A changed folder** is read again 250 ms after the first change, however many follow.
- **Names in a drive's own trash** get their number at the end: `name.ext.2`.
- **Two tmpfs mounts** are two drives, so files are copied between them.
- **Locks** on settings are `flock` locks.
- **What draws** can be chosen; see the README.

### Safer than the original

- Emptying the trash follows no links that a drive has in place of its trash folders or in them.
- Deleting for good, and emptying, don't go into other drives mounted inside a folder.
- Copying a folder into a second mount of itself stops, and doesn't go on for ever.
- Restoring from a drive's trash ignores notes that lead out of that drive.
- Links whose target isn't text stay as they are when they are moved.
- Items called `@x` or `-C…` can be compressed; `bsdtar` took such names for orders.
- Names as long as names can be can go to the trash and be duplicated.
- Folders with names that aren't UTF-8 in them can be deleted.
- Settings that couldn't be read whole are never written over.
- An image that was cut short while it was read isn't called burned.

### Better than the original with other machines

- A server that stops answering doesn't freeze the window.
- A large copy to a server goes on undisturbed when someone looks into the file meanwhile.
- A click on a notification brings the window back on Sway, too.

### Limits it shares with the original

- A program that is killed during a copy leaves a part of the file under its final name.
- FIFOs and devices are read like files when they are copied.
- Names that aren't UTF-8 can't be worked with.
- Ctrl pressed in the middle of a drag only counts if the compositor says so.

## What nobody has seen

Until someone tries it there, this is not known to work:

- most of it on a third iPad, or any ARM device. There `folio --bench` scrolled the three views under labwc
  ([the numbers](../README.md#on-a-third-ipad)), and nothing else was reported. The program for ARMv7, compiled for
  speed, passed the tests in an emulated Cortex-A9, but for four that the emulator can't run. It drew the same picture
  there, pixel by pixel, as on x86-64; only pictures shown at half their size are shrunk in another way, since the usual
  one crashes on 32 bits;
- aarch64: only built and tested once GitHub does it;
- a real GPU other than that iPad's. Whether pictures are right was only compared off the screen, with Mesa's imitation
  of OpenGL ES against those drawn in software (no colour differs by more than 2 of 255);
- fingers on a real screen, with touch mode or without;
- Hyprland, its round corners, its rules for windows;
- a real USB stick, an encrypted drive, the kernel's own drivers for FAT and exFAT, a drive pulled out during a burn;
- a server on another machine, or anything GVfs reaches in other ways than SSH and Samba, such as a phone;
- the real xdg-desktop-portal, Tailscale, Dropbox and LocalSend;
- how fast anything but scrolling is on slow machines.
