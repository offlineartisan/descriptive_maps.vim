#!/usr/bin/env python3
"""Direct Python ctypes FFI parity & benchmark harness for descriptive_maps.vim."""

import ctypes
import os
import statistics
import sys
import tempfile
import time

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SO_PATH = os.path.join(REPO_ROOT, "rattle_opt", "build", "libdmaps_rattle.so")
sys.path.insert(0, os.path.join(REPO_ROOT, "rplugin", "python3", "descriptive_maps"))
import parser as dmaps_parser


def load_lib():
    lib = ctypes.CDLL(SO_PATH)
    u32_p = ctypes.POINTER(ctypes.c_uint32)
    sz_p = ctypes.POINTER(ctypes.c_size_t)
    for name in ("dmaps_rattle_scan_comments_base", "dmaps_rattle_scan_comments_opt"):
        fn = getattr(lib, name)
        fn.argtypes = [u32_p, ctypes.c_size_t, ctypes.c_size_t, sz_p, ctypes.c_size_t]
        fn.restype = ctypes.c_size_t
    return lib


def check_parity(lib):
    cases = [
        ([1, 1, 0, 1, 1, 1, 0], 0),
        ([1, 1, 0, 1, 1, 1, 0], 2),
        ([1, 1, 0, 1, 1, 1, 0], 3),
        ([1, 1, 0, 1, 1, 1, 0], 6),
        ([1] * 25, 25),
        ([0] * 10, 5),
    ]
    for flags, idx in cases:
        arr = (ctypes.c_uint32 * len(flags))(*flags)
        out_b = (ctypes.c_size_t * max(1, len(flags)))()
        out_o = (ctypes.c_size_t * max(1, len(flags)))()
        cb = lib.dmaps_rattle_scan_comments_base(arr, len(flags), idx, out_b, len(flags))
        co = lib.dmaps_rattle_scan_comments_opt(arr, len(flags), idx, out_o, len(flags))
        assert cb == co and list(out_b)[:cb] == list(out_o)[:co]

    # Compare against Python ParsedLine.comments on non-line-0 mapping
    with tempfile.NamedTemporaryFile("w", suffix=".vim", delete=False) as tf:
        tf.write('" c1\n" c2\n" c3\nnnoremap ,a :echo 1<CR>\n')
        path = tf.name
    try:
        pl = dmaps_parser.ParsedLine("n  ,a           :echo 1<CR>", "        Last set from " + path)
        assert pl.comments == ["c1", "c2", "c3"]
        flags = [1, 1, 1, 0]
        arr = (ctypes.c_uint32 * 4)(*flags)
        out_o = (ctypes.c_size_t * 4)()
        co = lib.dmaps_rattle_scan_comments_opt(arr, 4, 3, out_o, 4)
        assert co == len(pl.comments) and list(out_o)[:co] == [0, 1, 2]
    finally:
        os.unlink(path)

    print("FFI_PARITY: PASS (scan_comments base == opt == Python)")


def bench_ffi(lib, rounds=25):
    flags = [1] * 64 + [0]
    arr = (ctypes.c_uint32 * len(flags))(*flags)
    out = (ctypes.c_size_t * len(flags))()
    for _ in range(50):
        lib.dmaps_rattle_scan_comments_base(arr, len(flags), 64, out, len(flags))
        lib.dmaps_rattle_scan_comments_opt(arr, len(flags), 64, out, len(flags))

    iters = 5000
    tb, to = [], []
    for _ in range(rounds):
        t0 = time.perf_counter_ns()
        for _ in range(iters):
            lib.dmaps_rattle_scan_comments_base(arr, len(flags), 64, out, len(flags))
        tb.append((time.perf_counter_ns() - t0) / iters)
        t0 = time.perf_counter_ns()
        for _ in range(iters):
            lib.dmaps_rattle_scan_comments_opt(arr, len(flags), 64, out, len(flags))
        to.append((time.perf_counter_ns() - t0) / iters)
    mb, mo = statistics.median(tb), statistics.median(to)
    print(f"RATTLE_FFI scan_comments (64-line comment block): base={mb:.1f} ns, opt={mo:.1f} ns, speedup={mb/mo:.2f}x")


if __name__ == "__main__":
    lib = load_lib()
    check_parity(lib)
    bench_ffi(lib)
