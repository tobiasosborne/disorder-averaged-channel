"""Sparse left-looking LDL^T for the fixed, symmetrically ordered grid pattern."""

import numpy as np
from numba import njit


@njit(cache=True)
def symbolic(indptr, indices):
    n = len(indptr)-1
    parent = np.full(n, -1, dtype=np.int64)
    mark = np.full(n, -1, dtype=np.int64)
    counts = np.zeros(n, dtype=np.int64)
    row_ptr = np.zeros(n+1, dtype=np.int64)
    for k in range(n):
        mark[k] = k
        visited = 0
        for at in range(indptr[k], indptr[k+1]):
            j = indices[at]
            if j >= k:
                break
            while mark[j] != k:
                if parent[j] == -1:
                    parent[j] = k
                counts[j] += 1
                visited += 1
                mark[j] = k
                j = parent[j]
        row_ptr[k+1] = row_ptr[k]+visited
    mark[:] = -1
    row_col = np.empty(row_ptr[-1], dtype=np.int32)
    for k in range(n):
        mark[k] = k
        out = row_ptr[k]
        for at in range(indptr[k], indptr[k+1]):
            j = indices[at]
            if j >= k:
                break
            while mark[j] != k:
                row_col[out] = j
                out += 1
                mark[j] = k
                j = parent[j]
        row_col[row_ptr[k]:out].sort()
    col_ptr = np.zeros(n+1, dtype=np.int64)
    col_ptr[1:] = np.cumsum(counts)
    used = col_ptr[:-1].copy()
    col_row = np.empty(col_ptr[-1], dtype=np.int32)
    for k in range(n):
        for at in range(row_ptr[k], row_ptr[k+1]):
            j = row_col[at]
            col_row[used[j]] = k
            used[j] += 1
    return row_ptr, row_col, col_ptr, col_row


@njit(cache=True)
def solve(indptr, indices, row_ptr, row_col, col_ptr, col_row, diagonal, rhs):
    n = len(diagonal)
    used = col_ptr[:-1].copy()
    d = diagonal.copy()
    y = np.zeros(n)
    val = np.empty(col_ptr[-1])
    for k in range(n):
        for at in range(indptr[k], indptr[k+1]):
            j = indices[at]
            if j >= k:
                break
            y[j] = -1.
        for at in range(row_ptr[k], row_ptr[k+1]):
            j = row_col[at]
            yj = y[j]
            y[j] = 0.
            if d[j] == 0.:
                return np.full(n, np.nan)
            lkj = yj/d[j]
            for loc in range(col_ptr[j], used[j]):
                y[col_row[loc]] -= val[loc]*yj
            d[k] -= lkj*yj
            val[used[j]] = lkj
            used[j] += 1
    x = rhs.copy()
    for j in range(n):
        for at in range(col_ptr[j], col_ptr[j+1]):
            x[col_row[at]] -= val[at]*x[j]
    x /= d
    for j in range(n-1, -1, -1):
        for at in range(col_ptr[j], col_ptr[j+1]):
            x[j] -= val[at]*x[col_row[at]]
    return x
