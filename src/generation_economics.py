def marginal_cost(
    fuel_price,
    carbon_price,
    efficiency,
    emission_factor,
    variable_om=0
):
    if not 0 < efficiency <= 1:
        raise ValueError(
            "Efficiency must be between 0 and 1"
        )

    fuel_cost = fuel_price / efficiency

    carbon_cost = (
        carbon_price *
        emission_factor /
        efficiency
    )

    return fuel_cost + carbon_cost + variable_om


def clean_spread(
    power_price,
    fuel_price,
    carbon_price,
    efficiency,
    emission_factor
):
    cost = marginal_cost(
        fuel_price,
        carbon_price,
        efficiency,
        emission_factor
    )

    return power_price - cost