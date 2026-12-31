# Measuring this port against other programs

`tools/measure` starts each program, does the same with it and prints a table. It knows nothing of
how a program is made: it sees what goes over the wire to the compositor, and what Linux says in `/proc`.

    tools/measure blood=build/folio qt=/usr/bin/folio            about three minutes for each program
    tools/measure --quick blood=build/folio qt=/usr/bin/folio    about one minute for each, less exact
    tools/measure --table before.txt after.txt                   results of earlier runs, side by side

It needs Python 3, sway or another wlroots compositor or Hyprland, and `grim`. Leave mouse and keyboard
alone meanwhile. The line that begins with `json` holds everything that was measured; keep the output to compare it later.

## What happens

One run that doesn't count fills the caches. Then the programs take turns: start in a small folder, open
one with 10,000 empty files by typing its path, scroll 300 steps of 40 pixels at 60 Hz as on a touchpad,
scroll on to the end, rest for 30 seconds. After three such runs come ten starts for the time alone, and
three with the program's files pushed out of memory. The table shows the median, and the lowest and
highest in brackets.

## What the numbers mean

| Number | What it is | Where it misleads |
| --- | --- | --- |
| First frame | From just before the program is executed until it hands the compositor a first picture for its window | The picture may be empty |
| A frame has contents | The same, until the first picture with half or more of the contrast of the finished window | Which frame that is, is looked up once with `grim`, and the number is used for every start. In a program that fades in it can be one frame off |
| Stands still | Until the last frame before half a second without any | Something that blinks or spins never stands still |
| Files not in memory | Contents again, after Linux was asked to forget the files the program maps | Files that are read and not mapped, or that others have in use, stay. Only a restart is a true first start |
| Memory written by it | What it made itself and nobody can share or drop, with what was swapped out | The best number to compare: it is the same whatever else runs. Files and the window's own pictures are missing |
| All that only it uses | The same, and the parts of files in memory that no other program has open. What would be free again if the program ended | Depends on what else runs: with a second Qt program open, a Qt program seems to need a third of it. And Linux can drop files when memory is short |
| With its share of the rest | The same, and of what several use an equal part each | Depends on what else runs, too. On a desktop whose shell uses Qt a Qt program looks smaller than on one without |
| Files in memory | How much of the program, its libraries, fonts and caches is in memory, shared or not | Read ahead by Linux, so more than was needed |
| Most at any time | The highest resident memory | Counts shared files in full. Good for "does it fit", not for adding up |
| Opening the folder | From pressing Return until the window stands still | |
| Processor | Time on the processor of all threads and children, while scrolling | Has to be read with the number of frames: a program that skips frames saves work. What the graphics processor does isn't in it |
| The compositor's | What the compositor needed meanwhile | A program that says exactly what changed saves the compositor work. Other windows count too |
| Frames, longest wait | Pictures handed over while scrolling, and the longest time between two | A headless compositor asks for a picture every 16 ms, not 16.7, so there can be a few more than steps |
| Wake-ups | How often any thread went to sleep and woke, a second, after some seconds of rest | Work that comes once a minute is mostly missed; use `--rest 120` |
| Program, stripped | Size of the executable without symbols | What is built into one program, another has in libraries: read both lines together |
| Libraries only it uses | Those in memory at the end that no other measured program has, without the C and C++ libraries | Libraries that are opened only for a PDF or a film are missing, and so are files that belong to the package: pictures, translations, QML |

The memory for the window's own pictures is shared with the compositor: half of it is in the third number,
and all of it in the second when the compositor isn't looking at it at that moment. With a graphics driver it
is in none, nor is much else that the driver keeps for the program.
The line "drawn by" tells which of the two it was. Drivers that only imitate a graphics processor
(llvmpipe) show as "by the processor". Programs tidy up when they have nothing to do, so memory is read
two to three seconds after the window stands still; what it was before is in "most at any time".

## Fair to both

- **Same view, same text size, same window size.** Look at the pictures of `--shots DIR`. Both programs
  read `[font] base-size` from `~/.config/omarchy/shell.toml`.
- **What one of them doesn't do yet costs nothing.** In the column view the original shows the chosen
  file beside the list, and the folders above. As long as another program leaves that place empty, use the
  list view: press Ctrl+2 once and close the window. Both programs keep the view in `~/.config/folio/folio.conf`.
- **The original waits on purpose.** Its first frames are empty: it shows its contents when the
  compositor has settled the window's size, or after 150 ms, and fades them in for 100 ms. Hyprland
  settles the size soon, sway doesn't change it. So neither "first frame" nor "contents" alone tells how
  fast it is; both are in the table.
- **The original can draw in two ways.** By default Qt uses OpenGL. Without a real graphics driver that is
  imitated, and slow and large. `QT_QUICK_BACKEND=software` is then the fairer choice:
  `"qt=env QT_QUICK_BACKEND=software folio"`. This port has `--renderer gpu` and `--renderer software`.
  Compare like with like, or each as its users get it, and say which. And look at "it said"
  below the table: a program that can't use the graphics processor may go on without.
- **Build both for release**, and for the same processor. An original without QtPdf or QtMultimedia lacks nothing
  here, since those are loaded with the first PDF or film.
- **Empty files leave out thumbnails.** For those take a folder of pictures, `--folder DIR`. They are
  kept in `~/.cache/thumbnails`, which both programs share: the first run makes them, and the others only read them.
- **Nothing else should run.** The table comes with a warning when the machine was busy. A
  program that is open already may take over the new window, so close it first. On a tablet, plug in the
  charger, and set the processor to one speed (`cpupower frequency-set -g performance`).
- **Watching costs a little**, the same for every message: the table says how much a question to the
  compositor and its answer take longer.

## On an iPad 3 with Linux

Copy `tools/drive` and `tools/measure` into one folder and run `measure` in a terminal inside the
session. The new window takes the keyboard, so nothing has to be touched. If the compositor puts windows side by
side, start the terminal on another workspace or measure over ssh, with `WAYLAND_DISPLAY` and
`XDG_RUNTIME_DIR` set as in the session. The scroll is one of a touchpad. A finger on the glass
makes the same frames, and `drive swipe` plays one through `/dev/uinput` (as root).

For 60 frames a second three numbers matter: frames (300 for 300 steps), the longest wait (17 ms, or
33 when one was missed), and processor time (below 5000 ms, less what the compositor needs if both share a core).

Without Python, `folio --bench 5 ~/some/folder` does it alone, also over ssh: it scrolls the folder in
columns, list and grid, steadily and with flicks, five seconds each, in software and with OpenGL ES, and
prints for each line the frames, those missed, the processor's time for one (mean, 95 of 100, worst), draw
calls, what was sent to the graphics processor and what was painted in software, and the most memory.
In touch mode, in a window narrower than 1000 interface pixels, two more lines slide the sidebar and the details in
and out over the grid. `--renderer gpu` or `--renderer software` tries only one. For 60 frames a second nothing should be missed,
and the worst processor time should stay well below 16 ms.

If every line misses as many frames as it shows, however little each took, it isn't the program: something shows
a picture only at every second refresh. On the iPad 3 that was the display's driver, which waits for two of them unless
`apple_sgx.latch_mode` is `Y`. `/sys/kernel/debug/apple-sgx/flip_stats` tells: `extra_vbi` then grows with each picture.
`/sys/kernel/debug/apple-sgx/gpu`, read before and after, gives the time the graphics processor was busy.
