import numpy as np
import pandas as pd

from scipy.optimize import milp, Bounds, LinearConstraint


def optimize_battery(
    forecast,
    power_capacity=10,
    energy_capacity=20,
    round_trip_efficiency=0.90,
    degradation_cost=2.0
):

    forecast = np.asarray(forecast, dtype=float)
    n = len(forecast)

    eta_c = np.sqrt(round_trip_efficiency)
    eta_d = np.sqrt(round_trip_efficiency)

    # Variables: charge, discharge, SOC, binary mode
    objective = np.concatenate([
        forecast + degradation_cost,
        -forecast + degradation_cost,
        np.zeros(n),
        np.zeros(n)
    ])

    lower = np.zeros(4 * n)

    upper = np.concatenate([
        np.full(n, power_capacity),
        np.full(n, power_capacity),
        np.full(n, energy_capacity),
        np.ones(n)
    ])

    integrality = np.concatenate([
        np.zeros(3 * n),
        np.ones(n)
    ])

    # State of charge balance
    A_eq = np.zeros((n + 1, 4 * n))

    for t in range(n):

        A_eq[t, t] = -eta_c
        A_eq[t, n + t] = 1 / eta_d
        A_eq[t, 2 * n + t] = 1

        if t > 0:
            A_eq[t, 2 * n + t - 1] = -1

    # End-of-day SOC = 0
    A_eq[n, 3 * n - 1] = 1

    equality = LinearConstraint(
        A_eq,
        np.zeros(n + 1),
        np.zeros(n + 1)
    )

    # Prevent simultaneous charging/discharging
    A_ub = np.zeros((2 * n, 4 * n))

    for t in range(n):

        A_ub[t, t] = 1
        A_ub[t, 3 * n + t] = -power_capacity

        A_ub[n + t, n + t] = 1
        A_ub[n + t, 3 * n + t] = power_capacity

    inequality = LinearConstraint(
        A_ub,
        np.full(2 * n, -np.inf),
        np.concatenate([
            np.zeros(n),
            np.full(n, power_capacity)
        ])
    )

    result = milp(
        c=objective,
        integrality=integrality,
        bounds=Bounds(lower, upper),
        constraints=[equality, inequality]
    )

    if not result.success:
        raise RuntimeError(result.message)

    return pd.DataFrame({
        "charge": result.x[:n],
        "discharge": result.x[n:2*n],
        "soc": result.x[2*n:3*n]
    })