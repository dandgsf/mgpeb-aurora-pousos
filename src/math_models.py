"""Modelagem matematica aplicada ao pouso e a estabilizacao da base."""


def estimate_remaining_fuel(initial_fuel, consumption_rate, time_units):
    """Funcao linear do combustivel restante: C(t) = C0 - k * t."""

    remaining = initial_fuel - (consumption_rate * time_units)
    if remaining < 0:
        return 0
    return remaining


def describe_fuel_model(initial_fuel, consumption_rate, time_units):
    """Produz uma interpretacao textual da funcao linear adotada."""

    remaining = estimate_remaining_fuel(initial_fuel, consumption_rate, time_units)
    return {
        "formula": "C(t) = C0 - k * t",
        "initial_fuel": initial_fuel,
        "consumption_rate": consumption_rate,
        "time_units": time_units,
        "remaining_fuel": remaining,
        "analysis": (
            "Quanto maior o tempo de espera, menor o combustivel restante. "
            "Por isso o MGPEB monitora modulos criticos antes de autorizar novos pousos."
        ),
    }
