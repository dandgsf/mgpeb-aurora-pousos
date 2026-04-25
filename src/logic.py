"""Regras booleanas e fluxo de decisao do MGPEB."""

from src.math_models import estimate_remaining_fuel

FUEL_MINIMUM = 30
EMERGENCY_FUEL_MINIMUM = 20
MAX_SIMULATED_WAIT = 3
FUEL_RATE_PER_CYCLE = 2


def build_boolean_map(module, environment):
    """Retorna as entradas booleanas que alimentam a decisao."""

    fuel_ok = module["combustivel"] >= FUEL_MINIMUM
    atmosphere_ok = environment["atmosfera_ok"] and not environment["tempestade_po"]
    wind_ok = environment["vento_lateral"] <= environment["limite_vento"]
    area_free = environment["area_livre"]
    sensors_ok = module["sensores_ok"]
    emergency_priority = (
        module["prioridade"] >= 5
        and module["criticidade"] >= 5
        and module["combustivel"] >= EMERGENCY_FUEL_MINIMUM
    )

    return {
        "fuel_ok": fuel_ok,
        "atmosphere_ok": atmosphere_ok,
        "wind_ok": wind_ok,
        "area_free": area_free,
        "sensors_ok": sensors_ok,
        "emergency_priority": emergency_priority,
    }


def authorize_landing(module, environment):
    """Aplica a expressao booleana principal do sistema."""

    states = build_boolean_map(module, environment)
    authorize = (
        states["sensors_ok"]
        and states["area_free"]
        and states["atmosphere_ok"]
        and states["wind_ok"]
        and (states["fuel_ok"] or states["emergency_priority"])
    )

    if authorize:
        decision = "AUTORIZADO"
        reason = "Pouso liberado pelas regras booleanas do MGPEB."
    elif not states["sensors_ok"]:
        decision = "ALERTA"
        reason = "Sensores inconsistentes bloquearam o pouso."
    elif not states["area_free"]:
        decision = "ESPERA"
        reason = "Area de pouso indisponivel no momento."
    elif not states["atmosphere_ok"]:
        decision = "ESPERA"
        reason = "Condicoes atmosfericas nao estao seguras."
    elif not states["wind_ok"]:
        decision = "ESPERA"
        reason = "Vento lateral acima do limite operacional."
    else:
        decision = "ALERTA"
        reason = "Combustivel insuficiente para pouso comum e sem prioridade emergencial."

    return {
        "decision": decision,
        "reason": reason,
        "states": states,
    }


def process_landing_queue(queue, environment):
    """Processa a fila de pouso usando while, listas e pilha de alertas."""

    dynamic_environment = environment.copy()
    landed = []
    waiting = []
    alert_modules = []
    alert_stack = []
    history = []

    while len(queue) > 0:
        if len(landed) >= 4:
            dynamic_environment["area_livre"] = False

        module = queue.pop(0)
        analysis = authorize_landing(module, dynamic_environment)

        history.append(
            {
                "id": module["id"],
                "decision": analysis["decision"],
                "reason": analysis["reason"],
            }
        )

        if analysis["decision"] == "AUTORIZADO":
            landed.append(module)
        elif analysis["decision"] == "ESPERA":
            waiting.append(module)
            alert_stack.append(f'{module["id"]}: em espera por restricao operacional')
        else:
            alert_modules.append(module)
            alert_stack.append(f'{module["id"]}: alerta critico - {analysis["reason"]}')

    return {
        "landed": landed,
        "waiting": waiting,
        "alert_modules": alert_modules,
        "alert_stack": alert_stack,
        "history": history,
    }


def simulate_waiting_cycle(waiting_modules):
    """Aplica uma perda linear de combustivel aos modulos em espera."""

    updated_modules = []
    for module in waiting_modules:
        updated = module.copy()
        updated["combustivel"] = estimate_remaining_fuel(
            updated["combustivel"],
            FUEL_RATE_PER_CYCLE,
            MAX_SIMULATED_WAIT,
        )
        updated_modules.append(updated)
    return updated_modules
