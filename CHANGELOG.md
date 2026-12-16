# Changelog

## v0.2.1 — 2026-12-16

- Scale editor controls, labels, dialogs, and selection handles using the X11 session DPI. Fractional scaling and compact window layouts keep their mouse targets aligned.
- Keep exported screenshots at capture resolution across UI scales.

## v0.2.0 — 2026-11-26

- Load editor settings from `$XDG_CONFIG_HOME/s2/config.ini` (`~/.config/s2/config.ini` by default) on startup. Move customizations from `config.h` to the matching INI sections.
- Embed the documented defaults in every executable and expose them with `s2 --print-config`.

## v0.1.1 — 2026-11-26

- Publish fully static Linux executables for x86_64 and AArch64, with SHA-256 checksums and relink archives.
- Add a curl installer for per-user installation, upgrades, and removal.

## v0.1.0 — 2026-10-31

- Redesign the native editor with CUI, embedded Geist fonts/icons, centered responsive bars, themes, and a themed About dialog with a repository link.
- Make regular tileable windows the default; add `--modal` for floating dialog hints and mode-aware Escape behavior. Support graceful WM Quit with successful cancellation status.
- Improve cursor/drawing responsiveness through X-server capture caching, cached chrome/text, bounded motion coalescing, cropped previews, and exact sliding-sum blur.
- Add shape/text rotation, aspect-preserving resize, constrained drawing, curved connectors, configurable arrow ends, reverse cycling and endpoint toggles.
- Select new annotations automatically; expose selected-object dimensions, stroke/fill colors, gradient fills and independent rectangle/circle outlines.
- Improve numbered pins and text shaping, typography, styling, caret/selection editing, UTF-8 handling and embedded font distribution.
- Add cursor-centered zoom, Ctrl-drag panning and reliable keyboard zoom/fit.
- Use seconds/microseconds and exclusive creation for timestamped saves. Save only with Ctrl+S/Save, honoring explicit `-o` paths; Enter only finishes input.
- Add man page, current screenshots, configuration/controls documentation, and isolated native/regression/performance checks.
- Download checksum-pinned CUI through Make instead of tracking dependency sources; include CUI in offline source release archives.
- Add a GitHub Pages documentation and feature website with compiled Tailwind CSS, Geist typography, interactive previews, and accessible motion.
- Add `make release name=v0.1.0` to validate, package, checksum, tag, and publish releases.
