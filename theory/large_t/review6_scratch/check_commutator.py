"""Check the transpose identity and (7a) on open 7 by 7 squares."""

import numpy as np


def main():
    rng = np.random.default_rng(1284676)
    sites = np.array([(row, col) for row in range(7) for col in range(7)])
    adjacency = (np.abs(sites[:, None] - sites[None, :]).sum(axis=2) == 1)
    worst_ratio = 0.0
    worst_residual = 0.0
    near_poles = 0
    trials = 1600

    for trial in range(trials):
        endpoints = rng.choice(len(sites), size=2, replace=False)
        sea = np.setdiff1d(np.arange(len(sites)), endpoints)
        displacement = sites[endpoints[1]] - sites[endpoints[0]]
        axis = np.argmax(abs(displacement))
        distance = abs(displacement[axis])
        first_coordinate, last_coordinate = sites[endpoints, axis]
        coordinate = np.clip(
            sites[:, axis] - first_coordinate if last_coordinate >= first_coordinate
            else first_coordinate - sites[:, axis],
            0,
            distance,
        )
        h = 1 / 2.309 if trial % 2 == 0 else 10 ** rng.uniform(-2, 1)
        hamiltonian = np.diag(rng.normal(size=len(sites))) - h * adjacency
        h_sea = hamiltonian[np.ix_(sea, sea)]
        if trial % 4 == 0:
            energy = rng.choice(np.linalg.eigvalsh(h_sea))
            width = 10 ** rng.uniform(-8, -4)
            near_poles += 1
        else:
            energy = rng.normal(scale=1 + h)
            width = 10 ** rng.uniform(-7, 1)
        z = energy + 1j * width

        coupling = -hamiltonian[np.ix_(sea, endpoints)]
        waves = np.linalg.solve(h_sea - z * np.eye(len(sea)), coupling)
        schur = (
            hamiltonian[np.ix_(endpoints, endpoints)]
            - z * np.eye(2)
            - coupling.T @ waves
        )
        columns = np.zeros((len(sites), 2), dtype=complex)
        columns[endpoints] = np.eye(2)
        columns[sea] = waves

        commutator = hamiltonian * (coordinate[None, :] - coordinate[:, None])
        f_endpoints = np.diag(coordinate[endpoints])
        lhs = columns.T @ commutator @ columns
        rhs = schur.T @ f_endpoints - f_endpoints @ schur

        _, triangular = np.linalg.qr(columns)
        area = abs(np.prod(np.diag(triangular)))
        ratio = distance * abs(schur[0, 1]) / (2 * h * area)
        residual = np.max(abs(lhs - rhs)) / max(1.0, 2 * h * area)
        worst_ratio = max(worst_ratio, ratio)
        worst_residual = max(worst_residual, residual)
        assert ratio <= 1 + 1e-7
        assert residual < 1e-7

    print(f"{trials} trials, including {near_poles} at depleted eigenenergies")
    print(f"maximum d*kappa/(2*h): {worst_ratio:.10g}")
    print(f"maximum scaled transpose-identity residual: {worst_residual:.10g}")
    h = 1 / 2.309
    distance = 100
    cutoff = 4 * h + np.sqrt(2 * np.log(distance / h))
    bound = 2 * cutoff * h / distance + 2 * np.exp(-(cutoff - 4 * h) ** 2 / 2)
    print(f"benchmark cutoff {cutoff:.10g}, (7b) bound {bound:.10g}")


if __name__ == "__main__":
    main()
