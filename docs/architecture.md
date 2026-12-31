# How this port is built

One program, one thread that draws, no toolkit. It links the C library and nothing else; HarfBuzz,
FreeType, xkbcommon, EGL, GBM and OpenGL ES are opened with `dlopen` when something needs them.

## Layers of the program

| Module | What it does |
| --- | --- |
| `sys` | System calls. Every one answers a number, or `-errno`. No other module declares C functions. |
| `child` | Child processes, with time limits |
| `text`, `words` | Paths, URIs; what Folio says, in the user's language |
| `work` | What a thread at work and the window's thread tell each other |
| `mime` | File types from names and contents, their titles, and the kinds Folio knows |
| `apps` | Desktop entries, which app opens which type, starting them, and the terminal |
| `thumbs` | Thumbnails: the shared cache, reading pictures, thumbnailers, text on a page |
| `details`, `beside` | The column beside the files; what the app reads for it, plays in it and hears from plugins |
| `preview` | The preview's state: which view, stepping, what Folio says, reading texts and archives |
| `viewer`, `stage`, `previewing` | The preview's window: what it does, how it looks, and the program around it |
| `follow` | The preview as the main window sees it: a program that is told the selection and answers |
| `paper`, `pages` | Long texts, and the pages of a PDF, drawn a piece at a time as they come into sight |
| `markdown` | Markdown as blocks and runs of styled text |
| `cairo` | cairo and librsvg, opened when needed: pictures C libraries draw into |
| `pdf` | PDFs through Poppler: pages as pictures, their text to select |
| `media` | Films and sound through FFmpeg and ALSA: a player with one end in the window and one on a thread |
| `animation` | GIFs and WebPs that move, through the same player |
| `bus` | D-Bus over its socket |
| `places`, `drives`, `disks` | The sidebar's folders and drives, and what UDisks does to disks |
| `mounter` | Servers and phones, through GVfs |
| `plugins`, `manifest` | Running plugins and what they show; reading what they say |
| `notify` | Notifications, and other programs asking for a folder to be shown |
| `chooser` | File dialogs of other programs: what a portal's request asks for, and the answers |
| `drag`, `drops` | Files that are dragged: what is under them, folders that spring open, the picture at the pointer; and what windows do about it |
| `tips` | The words about a button, after a moment |
| `foot`, `asking` | The bar at the foot of a file dialog, and what keys and clicks do there |
| `dialogs` | Opens a window for each request, and answers it |
| `scene` | A window as retained layers, and what changed in them |
| `ink`, `raster`, `shaping`, `ligatures`, `pictures` | Text, icons and pictures, as masks and pixels all windows share |
| `gpu`, `soft` | Two painters for the same scene |

## A frame

A window is about a dozen layers: the bar at the top, the sidebar, each folder, a menu. A layer
keeps what was drawn into it, in coordinates of its own contents. Only a layer whose contents
changed is drawn again. Scrolling changes one thing, where its contents begin.

- With OpenGL ES each layer has a vertex buffer that stays with the driver. A scrolled frame sends
  one offset for each layer and draws from the buffers as they are. No vertices are sent, no text is
  measured and no pixel is touched by the processor.
- Without it, a buffer of shared memory remembers what it shows. Rows that only moved are moved, and
  just the strip that came into sight is painted.

## Rules for the modules behind the window

- No module but `jobs` starts threads. Work that can take long is a plain function that blocks, takes
  all it needs as owned values and a `folio.work.Job`, checks `job.stopped()` between steps, and
  returns an owned result. It needs `folio.sys.Sys` and nothing else that belongs to the window.
- State that lives with the window is a struct with functions that never wait. What it wants done it
  puts into a list (`wanted`) that the main loop takes; answers are handed back to a function.
- What is said to the user is a `folio.words.Said`: the original's English text as the key, so that
  the original's translations fit.
- Tests come from the original's, and use directories below `/tmp` that they make and remove.
