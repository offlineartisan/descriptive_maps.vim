# Target Sheet — `tjdevries/descriptive_maps.vim`

## 1. Repository & Upstream Policy
- **Upstream:** `https://github.com/tjdevries/descriptive_maps.vim` (default branch: `master`, base commit `ec2b043`)
- **Fork:** `https://github.com/offlineartisan/descriptive_maps.vim`
- **License:** MIT (`LICENSE` root file, Copyright (c) 2016 TJ DeVries; zero copyleft headers in source files)
- **AI policy / CONTRIBUTING:** None declared
- **Open PRs:** None (`[]`)

## 2. Intended Execution Environments & Build Matrix
| Target | Hot-Path Backend | Runtime / Arch | Verification Method |
|---|---|---|---|
| Neovim Python 3 rplugin | CPython (`rplugin/python3/descriptive_maps/`) | CPython 3.14.10 on x86-64 Linux (AMD Ryzen 9 7900X3D) | Native (`run`) |
| Rattle x86-64 reference | Compiled `libdmaps_rattle.so` (`-O3`, whole-program) | x86-64 Linux via `ctypes` | Native (`run`) |

## 3. Configuration Options
- `descriptive_maps#filter_case` (`FilterCase.default` vs `FilterCase.ignorecase`)
- `descriptive_maps#max_display_lhs` (default 25), `descriptive_maps#max_display_rhs` (default 40), `descriptive_maps#immediate_result` (default True)

## 4. Shipped-Build Impact Truth Table
- `rplugin/python3/descriptive_maps/parser.py` (`parse`, `ParsedLine.source_file`, `ParsedLine.comments`)
- `rplugin/python3/descriptive_maps/descriptor.py` (`option_filter`, `Descriptor.on_update`)

## 5. Exactness Contract
- **Regime A (Exact discrete / string / index semantics):** Bug fixes (`fix/comment-wrap-and-filter-case`) are isolated from optimizations (`opt/cache-comments-and-precompile-regex`).

## 6. Role of Rattle
- `dmaps_base` and `dmaps_opt` (`#![total]`, `proved = True`, 0 axioms, 0 `unproved`) prove equivalence between O(K^2) prepend comment collection and O(K) append+reverse collection with the line-0 termination invariant.
