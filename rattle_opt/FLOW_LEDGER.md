# Flow Ledger — `tjdevries/descriptive_maps.vim`

## License & Policy Gate
- Root license: MIT; target files (`parser.py`, `descriptor.py`): MIT, zero copyleft headers.
- AI policy: none declared; open PRs touching target files: none.

## Proved Rattle Crates (x86-64 Linux)
- `//base:dmaps_base` (`dmaps_base_test`): `#![total]`, `proved = True`, **0 axioms**, **0 `unproved`**, PASSED.
- `//opt:dmaps_opt` (`dmaps_opt_test`): `#![total]`, `proved = True`, **0 axioms**, **0 `unproved`**, PASSED.
- `//:dmaps_bridge` + `//:libdmaps_rattle.so`: built (`-O3`, whole-program), 2 exported C ABI symbols.
- Planted-bug check on Rattle `dmaps_opt`: changing `while lo + 1 < hi` to `while lo + 2 < hi` rejected by proof checker (`scan_comments_opt-returns-goal`); restored to GREEN.

## Direct Python `ctypes` FFI Parity & Timing (Pinned CPU-0, AMD Ryzen 9 7900X3D, Python 3.14.10, 25 rounds)
- `FFI_PARITY`: PASS (`scan_comments base == opt == Python`).
- `scan_comments` (64-line comment block): `rattle-base` 1485.4 ns vs `rattle-opt` 993.5 ns (`1.50x`).

## Correctness Fix Branch (`fix/comment-wrap-and-filter-case`)
- Recorded RED on unmodified `upstream/master` (`ec2b043`):
  - `test_line_zero_does_not_wrap_to_eof`: `AssertionError: ['unrelated footer comment'] != []`
  - `test_parse_ignores_orphan_last_set_from`: `IndexError: list index out of range`
  - `test_option_filter_respects_case_sensitive_default`: `AssertionError: [',Aa', ',aa'] != [',aa']`
- Fixed and verified GREEN (4/4 tests pass; 6/6 pass on combined series).

## Optimization Branch (`opt/cache-comments-and-precompile-regex`)
Pinned CPU-0 (`flock /tmp/rattlecage-bench-cpu0.lock taskset -c 0`, AMD Ryzen 9 7900X3D, CPython 3.14.10, 25 interleaved rounds after 10 warm-up calls):

| Workload | Upstream (`ec2b043`) | Native Backport | Speedup |
|---|---:|---:|---:|
| `comments` repeated access (50 mappings) | 1779.84 us | 2.73 us | 651.93x |
| `source_file` repeated access (50 mappings) | 23.16 us | 2.49 us | 9.31x |
| `parse` (100 lines / 50 mappings) | 86.89 us | 80.61 us | 1.08x |
| `comments` cold single scan (550-line vimrc) | 45.53 us | 43.10 us | 1.06x |
