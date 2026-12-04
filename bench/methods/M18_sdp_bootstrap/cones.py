"""Sparse Arrow-cone constraints and Arb verification of rounded dual certificates."""

from collections import defaultdict
from time import perf_counter

import clarabel
import numpy as np
from flint import arb
from scipy.sparse import coo_matrix, csc_matrix

from basis import as_ball, upper


class Cones:
    def __init__(self):
        self.rhs = []
        self.rows = []
        self.cols = []
        self.data = []
        self.cones = []
        self.bounds = []

    def variables(self, count, bound):
        start = len(self.bounds)
        self.bounds.extend([bound] * count)
        return np.arange(start, start + count)

    def add(self, cone, rhs, coefficients):
        """Slack b - A x lies in the cone. Coefficients list triples (row, column, value)."""
        start = len(self.rhs)
        self.rhs.extend(rhs)
        for row, col, value in coefficients:
            if value:
                self.rows.append(start + row)
                self.cols.append(col)
                self.data.append(value)
        self.cones.append((cone(len(rhs)), start, len(rhs)))

    def norm(self, indices, radius):
        self.add(clarabel.SecondOrderConeT, [radius] + [0.] * len(indices),
                 [(j + 1, col, -1.) for j, col in enumerate(indices)])

    def equal(self, rows, rhs):
        self.add(clarabel.ZeroConeT, rhs,
                 [(i, col, value) for i, row in enumerate(rows) for col, value in row.items()])

    def box(self, rows, rhs, errors):
        """Implement |A x - b| <= e, outward rounding the sides."""
        upper_sides = [upper(as_ball(b) + as_ball(e)) for b, e in zip(rhs, errors, strict=True)]
        lower_sides = [upper(-as_ball(b) + as_ball(e)) for b, e in zip(rhs, errors, strict=True)]
        count = len(rows)
        entries = []
        for i, row in enumerate(rows):
            for col, value in row.items():
                entries.extend([(i, col, value), (count + i, col, -value)])
        self.add(clarabel.NonnegativeConeT, upper_sides + lower_sides, entries)

    def measurement(self, y, factors):
        size = len(y)
        p = self.variables(1, 1.)[0]
        split = self.variables(2 * size, 1.).reshape(2, size)
        rows = []
        for i in range(size):
            row = {y[i]: 1.}
            for factor, variables in zip(factors, split, strict=True):
                row.update({j: -value for j, value in zip(variables, factor[i], strict=True)})
            rows.append(row)
        self.equal(rows, [0.] * size)
        self.add(clarabel.NonnegativeConeT, [0., 1.], [(0, p, -1.), (1, p, 1.)])
        for variables, probability in zip(split, (True, False), strict=True):
            # ||(1-r, 2c)|| <= 1+r iff ||c||^2 <= r. Here r is p or 1-p.
            entries = [(j + 2, col, -2.) for j, col in enumerate(variables)]
            if probability:
                self.add(clarabel.SecondOrderConeT, [1., 1.] + [0.] * size,
                         [(0, p, -1.), (1, p, 1.)] + entries)
            else:
                self.add(clarabel.SecondOrderConeT, [2., 0.] + [0.] * size,
                         [(0, p, 1.), (1, p, -1.)] + entries)
        return p

    def solve(self, objective, certify, time_limit):
        build_start = perf_counter()
        shape = len(self.rhs), len(self.bounds)
        a_mat = coo_matrix((self.data, (self.rows, self.cols)), shape=shape).tocsc()
        assert a_mat.nnz == len(self.data), "duplicate coordinates would require rounding analysis"
        b_vec = np.array(self.rhs)
        c_vec = np.zeros(shape[1])
        c_vec[objective] = 1.
        settings = clarabel.DefaultSettings()
        settings.verbose = False
        settings.max_threads = 1
        settings.max_iter = 100
        settings.time_limit = time_limit
        settings.tol_gap_abs = 2e-9
        settings.tol_feas = 2e-9
        settings.reduced_tol_gap_abs = 5e-7
        settings.reduced_tol_feas = 5e-7
        solver = clarabel.DefaultSolver(csc_matrix((shape[1], shape[1])), c_vec,
                                        a_mat, b_vec, [c for c, _, _ in self.cones], settings)
        preparation = perf_counter() - build_start
        answers = []
        for sign in (1, -1):
            started = perf_counter()
            if sign < 0:
                solver.update(q=-c_vec)
            solution = solver.solve()
            solved = perf_counter() - started
            checked_at = perf_counter()
            if certify:
                dual = self.verify(solution.z, objective, sign)
            else:
                dual = None
            answers.append((solution, dual, solved, perf_counter() - checked_at))
        return answers, preparation, shape, a_mat.nnz

    def verify(self, candidate, objective, sign):
        """A feasible dual bound even when the solver did not reach its stopping tolerance."""
        if not np.isfinite(candidate).all():
            return arb(0 if sign > 0 else -1)
        z = [as_ball(value) for value in candidate]
        for cone, start, length in self.cones:
            end = start + length
            if isinstance(cone, clarabel.ZeroConeT):
                continue
            if isinstance(cone, clarabel.NonnegativeConeT):
                for j in range(start, end):
                    if z[j] < 0:
                        z[j] = arb(0)
                continue
            assert isinstance(cone, clarabel.SecondOrderConeT)
            required = sum(value**2 for value in z[start + 1:end]).sqrt()
            if not z[start] >= required:
                z[start] = as_ball(upper(required))
            assert z[start] >= required
        stationarity = [arb(0) for _ in self.bounds]
        stationarity[objective] = arb(sign)
        for row, col, entry in zip(self.rows, self.cols, self.data, strict=True):
            stationarity[col] += as_ball(entry) * z[row]
        residual = sum(as_ball(bound) * abs(value)
                       for bound, value in zip(self.bounds, stationarity, strict=True))
        return -sum(as_ball(b) * value for b, value in zip(self.rhs, z, strict=True)) - residual
