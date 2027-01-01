# Folio in Blood

A port of [Folio](https://github.com/omacom/folio), Omarchy's file manager, from
Qt Quick and C++ to [Blood](https://github.com/anomalyco/blood). It exists for
machines on which every megabyte and every millisecond counts, above all the
iPad 3.

<p>
  <img width="480" alt="Folio in Blood grid view running on an iPad 3" src="screenshots/folio-grid.png" />
  <img width="280" alt="Folio in Blood touch mode in portrait orientation" src="screenshots/folio-touch.png" />
</p>

It uses no toolkit. It speaks the protocols of Wayland and D-Bus itself, and draws
in software or with the GPU, whichever suits the machine. A list that is scrolled
isn't drawn again: it moves. The only library it links is the C library. All
others are loaded when something needs them: xkbcommon with the first key,
FreeType and HarfBuzz for fonts and scripts that ask for them, Poppler for a PDF,
FFmpeg for a film, the graphics driver only if it is to draw.

It looks and works like the original: the same three views, previews, sidebar,
menus, keys, plugins, file dialogs and languages, and the same settings, pins,
recent files and thumbnails, so either can take over from the other. How to use it
is in the [original's README](https://github.com/omacom/folio#readme), and `?`
shows every key. [docs/parity.md](docs/parity.md) goes through the original
feature by feature and says what of it is here, how that was checked, and what is
missing.

## Compared with the original

|                                                |     Qt original |      This port |
|------------------------------------------------|----------------:|---------------:|
| Program, stripped                              |          5.8 MiB |         5.1 MiB |
| Libraries only it uses, besides                |  108 MiB, 69 files |         none |
| Memory it wrote, just started                  |         18.2 MiB |         1.1 MiB |
| the same after scrolling and a rest            |         39.7 MiB |         2.7 MiB |
| Everything that is there only for it, then     |         90.4 MiB |         7.5 MiB |
| Most memory at any time                        |        100.9 MiB |        29.5 MiB |
| Start to a window with contents                |          321 ms |           7 ms |
| the same, nothing in memory yet                |          407 ms |          13 ms |
| Opening a folder with 10,000 files             |          122 ms |          17 ms |
| Processor time for a frame scrolled            |          2.4 ms |         0.5 ms |
| the compositor's for the same frame            |          1.0 ms |         1.6 ms |
| Frames shown for 300 steps, longest wait       |      299, 33 ms |     288, 37 ms |
| Threads                                        |               6 |              1 |

The median of three runs, and of ten for starts, in the list view, on four cores of a
Xeon at 2.3 GHz with Sway 1.9 at 1280 by 800; both programs and the compositor drew in
software. The original is e01caf3, built for release with Qt 6.12.1. Of its
321 ms it waits up to 150 on purpose, for the compositor to settle the window's size.
A scrolled list moves on surfaces of its own here, which leaves more to the compositor:
one without a GPU, as this was, pays for that, and showed a few frames less.
Touch mode was off, and there was no touchscreen.
[docs/measuring.md](docs/measuring.md) says what each number means and where it
misleads; `tools/measure` makes the table on your own machine.

### On an iPad 3

It scrolls at 60 frames a second there, **if the display's driver shows a picture at
every refresh**. `folio --bench` on the device (PowerVR SGX543MP4, Omarchy A with labwc,
2048 by 1472 pixels), in `/usr/bin` with its 2,465 files, drawn by the GPU:

| View, scrolled    | Frames | Missed | Processor, mean | Worst  | Most memory |
|-------------------|-------:|-------:|----------------:|-------:|------------:|
| Columns, steadily |    115 |      1 |          2.7 ms | 6.5 ms |     27.9 MB |
| Columns, flicked  |    116 |      0 |          2.3 ms | 3.0 ms |     27.9 MB |
| List, steadily    |    117 |      0 |          2.7 ms | 5.2 ms |     27.9 MB |
| List, flicked     |    116 |      0 |          2.6 ms | 3.6 ms |     27.9 MB |
| Grid, steadily    |    116 |      0 |          3.2 ms | 7.4 ms |     37.5 MB |
| Grid, flicked     |    116 |      0 |          2.7 ms | 3.4 ms |     31.3 MB |

A frame has 16.7 ms. The GPU was busy 28 % of the time, with 2.6 ms for each pass, of
which a frame takes two: this program's and labwc's.

That was with `apple_sgx.latch_mode=Y`. With that kernel's default, `N`, its driver waits
for two refreshes to show one picture. Then everything on the screen stops at 30 a second,
this program too: it missed every other one in every view, drawn by the GPU or in software.
The original was not measured on the iPad.

**What these numbers don't show.** Those in the first table come from a virtual x86-64
machine without a screen and without a GPU. Nobody has reported yet how the port does

- with fingers on a real screen: the bench moves everything by itself, and touch mode was
  only tested with simulated touch input,
- with touch mode on that iPad: these numbers are older. `folio --bench` now also slides
  the sidebar and the details, in a window narrow enough for them,
- with a real USB stick: drives were formatted and burned through the real UDisks,
  but they were files that looked like sticks,
- under Hyprland, or with the real xdg-desktop-portal between it and another program.

## Touch mode

On a machine with a touchscreen everything is as large as a finger needs, and there are
buttons for what a finger has no keys for. This is the touch mode of `folio-touch`, the
Folio of Omarchy A.

- **A tap** opens a folder, or selects a file and shows its details. A swipe scrolls.
- **A finger that rests** lifts the file: its menu opens beside it. Moving on drags it, to a
  folder, a part of the path, a place in the sidebar or the trash. Held over a folder for a
  second, it opens that one.
- **Select** lets taps collect files, with what can be done with them at the foot. After Copy
  or Cut, **Paste Here** waits there while you look for the folder.
- **By width**: from 1000 pixels on the window is as ever. Below, as on a tablet held
  upright, the sidebar slides over the files and the details come from the side. Below 600,
  as on a phone, the places are the first screen and the details come from below.
- **In the preview** a swipe to a side goes to the next file, one down closes it, and two
  fingers zoom.

Without a touchscreen nothing of this is there. `touch=on` or `touch=off` under `[General]`
in `~/.config/folio/folio.conf` decides it for you.

## Install

On Omarchy, or any Arch Linux, x86-64:

    curl -LO https://github.com/alistairreay/folio-blood/releases/latest/download/folio-blood-x86_64.pkg.tar.zst
    sudo pacman -U folio-blood-x86_64.pkg.tar.zst

On aarch64 the same with `folio-blood-aarch64.pkg.tar.zst`, and on 32-bit ARM
(ARMv7 with NEON, such as the iPad 3) with `folio-blood-armv7h.pkg.tar.zst`.
The checksums are in `SHA256SUMS` beside them in
[Releases](https://github.com/alistairreay/folio-blood/releases). To compile it
yourself on x86-64 or aarch64:

    git clone https://github.com/alistairreay/folio-blood
    cd folio-blood/pkgbuild
    makepkg -si

This fetches the Blood compiler for the build only and runs the tests. The
compiler keeps a cache in `~/.cache/blood`, which you can delete.

The package `folio-blood` takes the place of the original's package, `folio`, and of
Omarchy A's, `folio-touch`: pacman asks before it removes that one. Your settings stay. The program is called
`folio` here, too. pacman lists what it can use besides, such as `poppler-glib` for
PDFs; without one of those, only what needs it is missing. To remove it again,
`sudo pacman -R folio-blood`.

`.github/workflows/package.yml` builds and tests the packages for all three
architectures on GitHub. It only runs when it is started by hand or when a version
is tagged; for a tag it adds the packages with their checksums to a release.

### 32-bit ARM

The package for ARMv7 is built on an x86-64 machine, with the
[ARMv7 port of Blood](https://github.com/alistairreay/blood/releases/tag/v0.0.28-linux-armv7-neon):

    pkgbuild/armv7
    pkgbuild/armv7 test

`pkgbuild/armv7` lists what that needs, and fetches the compiler (150 MB) the first
time. It leaves `dist/folio-blood-armv7h.pkg.tar.zst`, for `sudo pacman -U` on the
device. It is built for the Cortex-A9 with NEON, in Thumb-2 instructions, which
make it a quarter smaller. The second line runs the tests under emulation.

## Open and save dialogs

As with the original, other programs can have their Open and Save dialogs from
Folio. Put this in `~/.config/xdg-desktop-portal/hyprland-portals.conf`:

    [preferred]
    default=hyprland;gtk
    org.freedesktop.impl.portal.FileChooser=folio

and run `systemctl --user restart xdg-desktop-portal`. The dialog's windows have the
app id `folio-chooser`, as the original's do, so the same window rules fit.

## Drawing with the GPU, or without

On 32-bit machines the GPU draws, elsewhere the software. There a driver would take
several times the memory of the whole program, to save a fraction of a millisecond.
To choose:

    folio --renderer gpu
    folio --renderer software

It uses OpenGL ES 2 and hands its buffers to the compositor without a copy. That
needs a compositor with version 4 of `linux-dmabuf`, such as Hyprland, Sway or
GNOME, and a driver with GBM. If something is missing, it draws in software.

`folio --bench 5 DIR` scrolls each view of a folder by itself for five seconds and
tells how many frames there were, how many were missed, and what each took. With touch
mode, in a window less than 1000 pixels wide, it also slides the sidebar and the details.

## Build by hand

Needs Blood 0.0.28 or newer, Clang and lld.

    mkdir -p build
    BLOOD_CPU=generic blood build --opt 2 --lto full --strip-blame -o build/folio
    build/folio

Without `BLOOD_CPU=generic` the result needs a fairly recent processor. Translations,
formats and plugins are found in `share/folio` beside the program's folder, else in
`/usr/share/folio`; `FOLIO_SHARE` names another place. `package()` in
[pkgbuild/PKGBUILD](pkgbuild/PKGBUILD) shows where everything goes.

## Tests

    blood test
    tools/check --program build/folio

The first needs no display. It has the original's tests as its model, and works on
real files below `/tmp`. The interface is tested through the same keys, clicks and
touches that the window delivers. The second plays with the program in a headless
Sway: it types, drags, answers questions, and looks at what became of the files.

## Differences

[docs/parity.md](docs/parity.md) has them all. The ones to know:

- Wayland only. The original also runs on X11, through Qt.
- It has [touch mode](#touch-mode), which the original hasn't. `folio-touch` has it on an
  older Folio, where the buttons for view and sorting were still at the top. Here they stay
  under the sidebar, as in the original today, unless the window is too narrow for one. The
  words that touch mode adds are in English only, as there.
- Emptying the trash and deleting for good follow no links and don't go into other
  drives, where the original does.
- Drawings (SVG) with text or filters need librsvg. Films need FFmpeg 6 to 9. Sound
  goes to ALSA, so with PipeWire it needs `pipewire-alsa`.

## Layout

    src/sys, child, bus              system calls, other programs, D-Bus
    src/listing, folder, order       reading folders, and what is selected in one
    src/ops, transfer, trash         copying, moving, deleting, undoing
    src/archive, thumbs, details     archives, thumbnails, facts about a file
    src/places, drives, disks        the sidebar's rows, mounting, formatting
    src/mounter, plugins, notify     servers and phones, plugins, notifications
    src/pane, front, hand            a window: its state, its looks, its input
    src/popup, menus, dialogs        menus, questions, dialogs for others
    src/touch, drawer, sheet         touch mode: layouts, what slides over the files
    src/picking, lifted              touch mode: selecting, lifting, dragging
    src/preview, viewer, previewing  the preview: state, looks, window
    src/pdf, media, animation        what it shows with libraries, when needed
    src/scene, soft, gpu             a window as layers, and its two painters
    src/lift, wayland, app, main     lists that move, the protocol, the loop
    share                            translations, plugins, icon, desktop files
    pkgbuild                         the packages
    tools                            playing with it, measuring it

[docs/architecture.md](docs/architecture.md) explains how these fit together, and
[docs/plugins.md](docs/plugins.md) how to write a plugin; plugins for the original
work here as they are.

## License

[MIT](LICENSE), like the original, whose design, texts, translations, icons and
plugins it uses. [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) names everyone
whose work is in it.
