"""Finite-volume spectra with only the needed rows back-transformed."""

import ctypes
from time import perf_counter

import numpy as np
from scipy.linalg import cython_lapack
from scipy.linalg.lapack import dstevd


def lapack_function(name, signature):
    get_pointer = ctypes.pythonapi.PyCapsule_GetPointer
    get_pointer.argtypes = [ctypes.py_object, ctypes.c_char_p]
    get_pointer.restype = ctypes.c_void_p
    get_name = ctypes.pythonapi.PyCapsule_GetName
    get_name.argtypes = [ctypes.py_object]
    get_name.restype = ctypes.c_char_p
    capsule = cython_lapack.__pyx_capi__[name]
    return ctypes.CFUNCTYPE(None, *signature)(get_pointer(capsule, get_name(capsule)))


CHAR = ctypes.c_char_p
INT = ctypes.POINTER(ctypes.c_int)
ARR = np.ctypeslib.ndpointer(dtype=np.float64, flags="F_CONTIGUOUS")
dstemr = lapack_function(
    "dstemr",
    [CHAR, CHAR, INT, ARR, ARR, ARR, ARR, INT, INT, INT, ARR, ARR, INT, INT,
     np.ctypeslib.ndpointer(dtype=np.int32, flags="F_CONTIGUOUS"),
     INT, ARR, INT, np.ctypeslib.ndpointer(dtype=np.int32, flags="F_CONTIGUOUS"), INT, INT],
)
I = ctypes.c_int
kernels = ctypes.CDLL(__file__.replace("spectrum.py", "kernels.so"))
reduce_band = kernels.reduce_band_tiled
reduce_band.argtypes = [ARR, I, I, ARR, I]
reduce_band.restype = I


def bands(potential, extra=0):
    side = potential.shape[0]
    n = side * side
    band = np.zeros((side + 1 + extra, n), order="F")
    band[0] = potential.ravel()
    band[1, :-1] = -1
    band[1, side-1::side] = 0
    band[side, :-side] = -1
    return band


def tridiagonal_vectors(diagonal, off):
    """Call MRRR with a single eigenvector array and linear work arrays."""
    n = len(diagonal)
    vectors = np.empty((n, n), order="F")
    values = np.empty(n)
    support = np.empty(2*n, dtype=np.int32)
    work = np.empty(18*n)
    integer_work = np.empty(10*n, dtype=np.int32)
    count, info = I(), I()
    dummy = np.zeros(1)
    dstemr(
        b"V", b"A", I(n), diagonal, off, dummy, dummy, I(0), I(0),
        count, values, vectors, I(n), I(n), support, I(1), work, I(len(work)),
        integer_work, I(len(integer_work)), info,
    )
    if info.value or count.value != n:
        raise ArithmeticError(f"DSTEMR info={info.value}, found {count.value} of {n}")
    return values, vectors


def local_spectrum(potential, radius, driver="auto"):
    side = potential.shape[0]
    half = side // 2
    n = side * side
    start = perf_counter()
    band = bands(potential, extra=1)
    box = np.arange(n).reshape(side, side)[half-radius:half+radius+1, half-radius:half+radius+1]
    count = box.size
    local_rotation = np.zeros((count, n), order="F")
    local_rotation[np.arange(count), box.ravel()] = 1
    if reduce_band(band, n, side, local_rotation, count):
        raise MemoryError("Could not allocate band reduction panels")
    diagonal = band[0].copy()
    off = band[1].copy()
    reduced = perf_counter()
    if driver == "dc" or (driver == "auto" and n <= 2600):
        values, vectors, info = dstevd(diagonal, off[:-1], overwrite_d=1, overwrite_e=1)
        if info:
            raise ArithmeticError(f"DSTEVD info={info}")
    else:
        values, vectors = tridiagonal_vectors(diagonal, off)
    solved = perf_counter()
    local_vectors = local_rotation @ vectors
    return values, local_vectors, [reduced-start, solved-reduced, perf_counter()-solved]


