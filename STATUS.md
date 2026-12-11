# STATUS

**Updated:** 2026-12-11 · **Phase:** maintenance (build/run for client projects) · **Health:** One open defect in `run`

## Now / Next
1. **Fix: `gdcpps run debug` forwards game arguments as Godot engine flags.** Found running
   asset-flip on macOS (any platform is affected). `./gdcpps.sh run debug macos -- --mute --script f.txt`
   launches `Godot --path <project> --mute --script f.txt`; Godot takes `--script` as its own flag
   (run a GDScript) and exits with status 1, so the game never sees its args. A second `--` does not
   help: it is stripped too. Cause: `_game_args` (`scripts/run.py:56`) drops the leading `--`, and
   the debug command (`scripts/run.py:97`) appends the args right after `--path`. Godot needs a
   `--` before user args (they reach the game via `OS.get_cmdline_user_args()`). Fix: insert `"--"`
   between `--path <project>` and the game args when there are any; check the release path
   (`scripts/run.py:106`, the exported binary) the same way; add a case to `tests/test_cli.py`.
   Workaround in asset-flip: `play.sh` calls Godot directly.
2. **`init` should gitignore `.gdcpps/`.** Everything in it is per machine: `deps sync` writes
   `state/deps.json` with absolute paths, and every build rewrites `generated/` (also absolute
   paths). asset-flip tracked it from its first commit, so each build on another machine showed
   it modified; it is now ignored there (2026-10-10). Have `init` write a `.gitignore` with
   `.gdcpps/` (and `deps/`), and drop the stale `.gdcpps/README.txt` scaffold text.

Roadmap and phase checklist: `TODO.md`.

## Recently done

- 2026-12-11: **Godot 4.8 engine builds** need Python 3.10+ and `zstandard` (docs/USAGE.md; this
  Mac's `.venv` has it; the Windows launcher's `D:\Source\AIResearch\venv` still needs it).
- 2026-12-11: **Godot 4.8** (user). versions.json, docs, schema and example on 4.8; godot-cpp stays
  10.0.0 with the 4.7 API (its 4.8 API is on master only, untagged; Godot 4.8 loads 4.7
  extensions). `init` wrote the feature tag "4" for "4.8"; the iOS Info.plist edit matches 4.8's
  template (same fix as gdrss). 81 of 82 tests pass (`test_pack`: #80). The example, asset-flip,
  LockstepWorld and citypocalypse build and start headless on 4.8; golf-tools `just verify` passes.
- 2026-12-08: **Godot 4.7.2 and godot-cpp 10.0.0 (API 4.7)** (#55). versions.json, docs, schema
  and example; debug builds pass `api_version` 4.7 to godot-cpp; `compatibility_minimum` reads
  versions.json; iOS uses the `apple_embedded_xcode` template without its UIScene
  configuration (gdrss e083f04); GridMap and CSG go off with `physics_3d`. Gates: 81 Python
  tests; the example, citypocalypse and LockstepWorld build and load headless in
  4.7.2; asset-flip builds. Needs Python 3.10+ (`Path.write_text(newline=)`): this Mac's `.venv` is Python 3.12.
  Not run: release (engine), iOS, Android and Web builds.
- 2026-10-12 — **Android release builds** (`scripts/android.py`, `tests/test_android.py`): arm64 engine
  with the module (scons installs the pinned NDK), `gradlew generateGodotTemplates` for the template
  APK, an "Android" preset (arm64 only, icon), editor export signed with Godot's debug keystore or a
  manifest keystore (password via an env var, passed as `GODOT_ANDROID_KEYSTORE_RELEASE_*`); `run
  release android` installs with adb and starts `GodotApp`. Preset editing moved to
  `scripts/export_presets.py` (shared with iOS). Verified with asset-flip on a Galaxy S20 FE.
- 2026-10-12 — **iOS release builds** (`scripts/ios.py`, `tests/test_ios.py`): `build release ios`
  builds the arm64 engine library with the module (Metal, no MoltenVK), the Xcode template zip, an
  "iOS" export preset from `platforms.ios.export`, exports with the editor, and signs a `.app` with
  xcodebuild; `run release ios` installs and launches it with devicectl. Verified with asset-flip on an
  iPhone 14 Pro (Xcode 27). Notes: Xcode 26+ needs min iOS 15.0 (preset default); full LTO makes the
  final Xcode link slow (~20 min on an A18 Pro Mac); no iOS debug build.
- (earlier) macOS build/run support and local source-tree deps sync (`f71d687`); `run` forwards
  arguments after `--` (`3cefc37`).

## Blockers
None.

## Pointers
- CLI entry: `scripts/gdcpps.py`; run: `scripts/run.py`; build: `scripts/build.py`.
- Uncommitted local edits (2026-10-10, not from this note): `scripts/build.py`, `scripts/init.py`,
  `scripts/run.py`, `tests/test_cli.py`.
