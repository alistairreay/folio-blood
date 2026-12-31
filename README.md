# Folio in Blood

A port of [Folio](https://github.com/omacom/folio), Omarchy's file manager, from
Qt Quick and C++ to [Blood](https://github.com/anomalyco/blood). It exists for
machines on which every megabyte and every millisecond counts, above all the
third iPad.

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
| Program, stripped                              |          5.8 MiB |         4.9 MiB |
| Libraries only it uses, besides                |  108 MiB, 69 files |         none |
| Memory it wrote, just started                  |         18.2 MiB |         1.1 MiB |
| the same after scrolling and a rest            |         39.6 MiB |         2.8 MiB |
| Everything that is there only for it, then     |         89.8 MiB |         7.5 MiB |
| Most memory at any time                        |        100.4 MiB |        29.6 MiB |
| Start to a window with contents                |          331 ms |           9 ms |
| the same, nothing in memory yet                |          423 ms |          14 ms |
| Opening a folder with 10,000 files             |          108 ms |          19 ms |
| Processor time for a frame scrolled            |          3.1 ms |         0.5 ms |
| the compositor's for the same frame            |          1.3 ms |         1.6 ms |
| Frames shown for 300 steps, longest wait       |      294, 34 ms |     287, 38 ms |
| Threads                                        |               6 |              1 |

The median of three runs, and of ten for starts, in the list view, on four cores of a
Xeon at 2.3 GHz with Sway 1.9 at 1280 by 800; both programs and the compositor drew in
software. The original is e01caf3, built for release with Qt 6.12.1. Of its
331 ms it waits up to 150 on purpose, for the compositor to settle the window's size.
A scrolled list moves on surfaces of its own here, which leaves more to the compositor:
one without a GPU, as this was, pays for that, and showed a few frames less.
[docs/measuring.md](docs/measuring.md) says what each number means and where it
misleads; `tools/measure` makes the table on your own machine.

### On a third iPad

It scrolls at 60 pictures a second there, **if the display's driver shows a picture at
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

- with fingers on a real screen: the bench moves the lists by itself,
- with a real USB stick: drives were formatted and burned through the real UDisks,
  but they were files that looked like sticks,
- under Hyprland, or with the real xdg-desktop-portal between it and another program.

## Install

There is no release yet, so nothing to download. On Omarchy, or any Arch Linux, on
x86-64, and on aarch64, where nobody has tried it:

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
tells how many frames there were, how many were missed, and what each took.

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
- On a touch screen a tap opens, a swipe scrolls, and a finger that rests opens the
  menu. In the original a tap opens the menu and a swipe doesn't scroll a list.
- `folio-touch`, the original as Omarchy A changes it for tablets, has a touch mode with
  larger buttons and rows, a mode for selecting, and layouts for narrow windows. This is
  a port of the original, and has none of that.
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
