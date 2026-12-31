# Third-party notices

folio-blood is under the MIT License, see [LICENSE](LICENSE). It is made of, or from, the works
below. All of what they ask to be passed on is here or in the files named.

## Folio

The program this is a port of: how it looks and works, its texts and their translations
(`share/folio/i18n`), its plugins and their pictures (`share/folio/plugins`), its icons
(`src/icon.blood`, written by `tools/icons.py` after `src/Glyph.qml`, and `share/folio.svg`), the
files that tell the desktop of it (`share/`), `docs/plugins.md`, and what its tests check.

- Copyright (c) 2026 David Heinemeier Hansson
- MIT License, below
- Source: <https://github.com/omacom/folio>

Its licence says further: "Theme watching and the translator follow Omacut and Monologue (MIT, David
Heinemeier Hansson)." The Dropbox mark in `share/folio/plugins/dropbox/dropbox.svg` is Dropbox's.

## Omactivity in Blood, Omacalc in Blood

The layers this port started from: system calls, Wayland, D-Bus, fonts and glyphs, HarfBuzz and
FreeType, drawing in software and with OpenGL ES, and `pkgbuild/` with its workflow.

- Copyright (c) 2026 omactivity-blood contributors; Copyright (c) 2026 OrchardLinux contributors
  (Omactivity)
- Copyright (c) 2026 omacalc-blood contributors; Copyright (c) 2026 David Heinemeier Hansson
  (Omacalc)
- MIT License, below
- Source: <https://github.com/alistairreay/omactivity-blood>,
  <https://github.com/alistairreay/omacalc-blood>

## Blood

The standard library and the packages `image`, `svg`, `md`, `text.font` and `ui.tokens`, with
`color`, `xml`, `html` and `ansi` that those need. What of them the program uses is compiled into it.

- Copyright (c) 2026 Anomaly
- MIT License, below
- Source: <https://github.com/anomalyco/blood>; for ARMv7 <https://github.com/alistairreay/blood>

Blood names works that parts of it come from. These parts can be in the program:

| Work | In Blood | Copyright | Licence |
| --- | --- | --- | --- |
| Unicode's character data | `std/unicode.blood`, `std/text/norm_data.blood` | 1991-2026 Unicode, Inc. | Unicode License V3, below |
| Zstandard | the match planner in `std/compress/deflate` | Meta Platforms, Inc. and affiliates. All rights reserved. | BSD, below |
| libdeflate | the lazy search in `std/compress/deflate` | 2016 Eric Biggers, 2024 Google LLC | MIT, below |
| image-rs | WebP's filters and colours in `pkg/image` | PistonDevelopers and image-rs contributors | MIT, below |
| Żmij | writing numbers in `std/text` | 2025 Victor Zverovich | MIT, below |
| Dragonbox | writing numbers in `std/text` | 2020-2025 Junekey Jeon | Apache 2.0 with LLVM Exceptions |
| FDLIBM | numbers in `std/math` | 1993, 2004 Sun Microsystems, Inc. All rights reserved. | its own, below |

The archive of the compiler has the whole list, with every text, as `THIRD-PARTY-NOTICES.md`. The
packages carry it in `/usr/share/licenses/folio-blood/blood`.

## Unicode CLDR

`share/folio/formats`, which says how each place writes dates, times and numbers, is a table made
from the locale data in Qt 6, which comes from Unicode's Common Locale Data Repository.

- Copyright © 1991-2026 Unicode, Inc.
- Unicode License V3, below
- Source: <https://cldr.unicode.org>

## Used, and not part of this

The program opens libraries of the system when it needs them, and comes with none of them:
xkbcommon, FreeType, HarfBuzz, Mesa, cairo, librsvg, Poppler, FFmpeg, ALSA and libwebp, each under
its own licence. The same goes for the programs it starts, such as `bsdtar` and `fc-match`.

---

## MIT License

Permission is hereby granted, free of charge, to any person obtaining a copy of this software
and associated documentation files (the "Software"), to deal in the Software without
restriction, including without limitation the rights to use, copy, modify, merge, publish,
distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the
Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or
substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING
BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND
NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM,
DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

## BSD License (Zstandard)

The BSD License below applies to the Zstandard component listed above:

```text
BSD License

For Zstandard software

Copyright (c) Meta Platforms, Inc. and affiliates. All rights reserved.

Redistribution and use in source and binary forms, with or without modification,
are permitted provided that the following conditions are met:

 * Redistributions of source code must retain the above copyright notice, this
   list of conditions and the following disclaimer.

 * Redistributions in binary form must reproduce the above copyright notice,
   this list of conditions and the following disclaimer in the documentation
   and/or other materials provided with the distribution.

 * Neither the name Facebook, nor Meta, nor the names of its contributors may
   be used to endorse or promote products derived from this software without
   specific prior written permission.

THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS" AND
ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED
WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE
DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE FOR
ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES
(INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES;
LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON
ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT
(INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS
SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
```

## FDLIBM

1993 notice (SunPro):

```text
Copyright (C) 1993 by Sun Microsystems, Inc. All rights reserved.

Developed at SunPro, a Sun Microsystems, Inc. business.
Permission to use, copy, modify, and distribute this software
is freely granted, provided that this notice is preserved.
```

1993 notice (SunSoft, carried by FDLIBM 5.3 `s_atan.c`, `e_asin.c`, `e_acos.c`, `e_rem_pio2.c`):

```text
Copyright (C) 1993 by Sun Microsystems, Inc. All rights reserved.

Developed at SunSoft, a Sun Microsystems, Inc. business.
Permission to use, copy, modify, and distribute this
software is freely granted, provided that this notice
is preserved.
```

Notice carried by `k_tan.c` (2004 revision):

```text
Copyright 2004 Sun Microsystems, Inc.  All Rights Reserved.

Permission to use, copy, modify, and distribute this
software is freely granted, provided that this notice
is preserved.
```

## Unicode License V3

```text
UNICODE LICENSE V3

COPYRIGHT AND PERMISSION NOTICE

Copyright © 1991-2026 Unicode, Inc.

NOTICE TO USER: Carefully read the following legal agreement. BY
DOWNLOADING, INSTALLING, COPYING OR OTHERWISE USING DATA FILES, AND/OR
SOFTWARE, YOU UNEQUIVOCALLY ACCEPT, AND AGREE TO BE BOUND BY, ALL OF THE
TERMS AND CONDITIONS OF THIS AGREEMENT. IF YOU DO NOT AGREE, DO NOT
DOWNLOAD, INSTALL, COPY, DISTRIBUTE OR USE THE DATA FILES OR SOFTWARE.

Permission is hereby granted, free of charge, to any person obtaining a
copy of data files and any associated documentation (the "Data Files") or
software and any associated documentation (the "Software") to deal in the
Data Files or Software without restriction, including without limitation
the rights to use, copy, modify, merge, publish, distribute, and/or sell
copies of the Data Files or Software, and to permit persons to whom the
Data Files or Software are furnished to do so, provided that either (a)
this copyright and permission notice appear with all copies of the Data
Files or Software, or (b) this copyright and permission notice appear in
associated Documentation.

THE DATA FILES AND SOFTWARE ARE PROVIDED "AS IS", WITHOUT WARRANTY OF ANY
KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF
MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT OF
THIRD PARTY RIGHTS.

IN NO EVENT SHALL THE COPYRIGHT HOLDER OR HOLDERS INCLUDED IN THIS NOTICE
BE LIABLE FOR ANY CLAIM, OR ANY SPECIAL INDIRECT OR CONSEQUENTIAL DAMAGES,
OR ANY DAMAGES WHATSOEVER RESULTING FROM LOSS OF USE, DATA OR PROFITS,
WHETHER IN AN ACTION OF CONTRACT, NEGLIGENCE OR OTHER TORTIOUS ACTION,
ARISING OUT OF OR IN CONNECTION WITH THE USE OR PERFORMANCE OF THE DATA
FILES OR SOFTWARE.

Except as contained in this notice, the name of a copyright holder shall
not be used in advertising or otherwise to promote the sale, use or other
dealings in these Data Files or Software without prior written
authorization of the copyright holder.
```
