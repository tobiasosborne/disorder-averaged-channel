"""Local augmented-space vectors and checked bounds for their binary64 data."""

import sys
from pathlib import Path
from time import perf_counter

import numpy as np
from flint import arb, ctx

METHODS = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(METHODS / "M09_augmented_pc"))
from augmented import BudgetExceeded, build_graph, make_matrices, tail, upper  # noqa: E402

ctx.prec = 100
U = 2.0**-53
TINY = arb("1e-270")


def as_ball(value):
    return arb(float(value))


def chunked_gram(vectors):
    """Keep the dot error proportional to the block size, even for long vectors."""
    block_size = 512
    blocks = [vectors[:, i:i + block_size] @ vectors[:, i:i + block_size].T
              for i in range(0, vectors.shape[1], block_size)]
    if not blocks:
        return np.zeros((len(vectors), len(vectors))), arb(0)
    gamma = arb(4 * (block_size + len(blocks).bit_length()) * U)
    while len(blocks) > 1:
        last = blocks[-1:] if len(blocks) % 2 else []
        blocks = [blocks[i] + blocks[i + 1] for i in range(0, len(blocks) - 1, 2)] + last
    return blocks[0], gamma


def make_basis(graph, disorder, size, degree_cap=None):
    """Form the Krylov basis on the exactly reachable graph, without reorthogonalizing."""
    started = perf_counter()
    a = 4 + disorder / 2
    hamiltonian, outside_hamiltonian = make_matrices(graph, disorder, "uniform", 1)
    max_row = int(np.diff(hamiltonian.indptr).max())
    assert max_row <= 12
    assert 4 <= a <= 12

    vectors = np.zeros((size, graph.size))
    vectors[0, 0] = 1
    beta = np.zeros(size - 1)
    # beta[i] is the edge joining i and i+1. Use each exact dyadic value in the model.
    for i in range(size - 1):
        next_vector = hamiltonian @ vectors[i]
        if i:
            next_vector -= beta[i - 1] * vectors[i - 1]
        beta[i] = np.linalg.norm(next_vector)
        assert 0.1 < beta[i] < 2 * a
        vectors[i + 1] = next_vector / beta[i]
        # A floating arithmetic operation never makes a nonzero outside its inputs' support.
        reach = min(i + 1, len(graph.depth_counts) - 1)
        assert not np.any(vectors[i + 1, graph.depth_counts[reach]:])

    assert np.isfinite(vectors).all()
    # Gershgorin around the computed Gram matrix, with a bound on the error in each dot.
    raw_gram, gamma = chunked_gram(vectors)
    assert np.all(raw_gram.diagonal() < 3)
    assert gamma < arb("0.001")
    # This first bounds the norms via each computed diagonal, then bounds every dot error.
    norm_limit = arb(2)
    gram_error = gamma * norm_limit**2 + TINY
    gram_upper = max(upper(sum(abs(as_ball(entry) - int(i == j)) + gram_error
                               for j, entry in enumerate(row)))
                     for i, row in enumerate(raw_gram))
    radius = upper((1 + as_ball(gram_upper)).sqrt())
    assert radius < 1.01

    # The only equations used are for vectors supported strictly within the graph.
    # All local roundoff errors are bounded in norm, with coefficients relative to the
    # exact graph weights. There is no Lanczos error accumulation in this residual.
    residual = upper(arb((512 if degree_cap is not None else 256) * U) * a + TINY)

    # Change from (-i)^j to a phase depending on graph parity, which leaves all
    # spatial projectors real. Columns of matching parity acquire these real signs.
    signs = np.array([(-1)**(i // 2) for i in range(size)])
    factors = {}
    for spatial_radius in (0, 3):
        inside = graph.radii <= spatial_radius
        factors[spatial_radius] = tuple(
            region_factor(vectors[:, mask], signs, norm_limit) for mask in (~inside, inside)
        )
    forcing = None
    if degree_cap is not None:
        assert int(np.diff(outside_hamiltonian.indptr).max()) <= 12
        boundary_vectors = (outside_hamiltonian @ vectors[:-1].T).T
        # y'_i contains -i<H b_i, .> in ket phase, giving b_{i+1}'s parity
        # and a minus sign. Keeping the next-vector phase, the forcing is -L w.
        boundary_signs = np.array([(-1)**((i + 1) // 2) for i in range(size - 1)])
        forcing = region_factor(boundary_vectors, boundary_signs, arb(3 * a))
    return beta, radius, residual, factors, forcing, perf_counter() - started


def region_factor(vectors, signs, norm_limit):
    gram, gamma = chunked_gram(vectors)
    assert np.all(gram.diagonal() < float(norm_limit)**2 * 0.9)
    gram_error = gamma * norm_limit**2 + TINY
    size = len(gram)
    for i in range(size):
        gram[i, 1 - i % 2::2] = 0
    gram *= signs[:, None] * signs[None, :]
    gram = (gram + gram.T) / 2
    # The exact phase-adjusted projected Gram is no larger than C C^T in Loewner order.
    shift = max(1e-13, 4 * size * upper(gram_error))
    for _ in range(5):
        factor = np.linalg.cholesky(gram + shift * np.eye(size))
        for i in range(size):
            factor[i, 1 - i % 2::2] = 0
        rows = [[as_ball(value) for value in row] for row in factor]
        loewner_check = True
        for i in range(size):
            diagonal = arb(0)
            off_diagonal = arb(0)
            for j in range(size):
                delta = sum(a * b for a, b in zip(rows[i], rows[j], strict=True))
                delta -= as_ball(gram[i, j])
                if i == j:
                    diagonal = delta - gram_error
                elif i % 2 == j % 2:
                    off_diagonal += abs(delta) + gram_error
            loewner_check &= bool(diagonal > off_diagonal)
        if loewner_check:
            return factor
        shift *= 4
    raise ArithmeticError("could not certify inflated Gram factor")


def outward_decimal(value, lower_end, places=14):
    base = 10**places
    rounded = (value * base).lower().floor() if lower_end else (value * base).upper().ceil()
    integer = int(rounded.unique_fmpz())
    integer = max(0, min(base, integer))
    return f"{integer // base}.{integer % base:0{places}d}"
