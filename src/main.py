"""Execucao principal do prototipo MGPEB."""

from src.algorithms import (
    bubble_sort_by_priority,
    insertion_sort_by_arrival,
    search_by_type,
    search_highest_priority,
    search_lowest_fuel,
    selection_sort_by_fuel,
)
from src.data import build_environment, build_modules
from src.logic import process_landing_queue, simulate_waiting_cycle
from src.math_models import describe_fuel_model


def print_module(module):
    """Exibe os campos principais de um modulo."""

    print(
        f'  - {module["id"]} | tipo={module["tipo"]} | prioridade={module["prioridade"]} '
        f'| combustivel={module["combustivel"]} | chegada={module["tempo_chegada"]}'
    )


def print_module_list(title, modules):
    """Exibe uma lista de modulos."""

    print(title)
    if not modules:
        print("  - nenhum modulo nesta categoria")
        return

    for module in modules:
        print_module(module)


def print_search_summary(modules):
    """Mostra os resultados das buscas lineares."""

    lowest_fuel = search_lowest_fuel(modules)
    highest_priority = search_highest_priority(modules)
    communication_modules = search_by_type(modules, "comunicacao")

    print("BUSCAS LINEARES")
    print(f'  - Menor combustivel: {lowest_fuel["id"]} com {lowest_fuel["combustivel"]}')
    print(f'  - Maior prioridade: {highest_priority["id"]} com prioridade {highest_priority["prioridade"]}')
    print(f"  - Modulos do tipo comunicacao: {len(communication_modules)}")
    for module in communication_modules:
        print(f'    * {module["id"]}')
    print()


def print_sort_summary(modules):
    """Mostra os resultados das ordenacoes manuais."""

    by_priority = bubble_sort_by_priority(modules)
    by_arrival = insertion_sort_by_arrival(modules)
    by_fuel = selection_sort_by_fuel(modules)

    print("ORDENACOES")
    print("  - Fila reorganizada por prioridade:")
    for module in by_priority:
        print(f'    * {module["id"]} -> prioridade {module["prioridade"]}')

    print("  - Ordem cronologica de chegada:")
    for module in by_arrival:
        print(f'    * {module["id"]} -> chegada {module["tempo_chegada"]}')

    print("  - Ordem por combustivel critico:")
    for module in by_fuel:
        print(f'    * {module["id"]} -> combustivel {module["combustivel"]}')
    print()

    return by_priority


def print_decision_summary(results):
    """Exibe o resultado do processamento da fila de pouso."""

    print("RESULTADO DA FILA DE POUSO")
    for item in results["history"]:
        print(f'  - {item["id"]}: {item["decision"]} | {item["reason"]}')
    print()

    print_module_list("MODULOS POUSADOS", results["landed"])
    print()
    print_module_list("MODULOS EM ESPERA", results["waiting"])
    print()
    print_module_list("MODULOS EM ALERTA", results["alert_modules"])
    print()

    print("PILHA DE ALERTAS")
    if not results["alert_stack"]:
        print("  - nenhuma ocorrencia registrada")
    else:
        while len(results["alert_stack"]) > 0:
            print(f"  - {results['alert_stack'].pop()}")
    print()


def print_waiting_projection(waiting_modules):
    """Exibe a projecao linear de combustivel apos tempo de espera."""

    print("PROJECAO DOS MODULOS EM ESPERA")
    projected_modules = simulate_waiting_cycle(waiting_modules)

    if not projected_modules:
        print("  - nenhum modulo aguardando nova janela de pouso")
        print()
        return

    for module in projected_modules:
        print(f'  - {module["id"]}: combustivel projetado = {module["combustivel"]}')
    print()


def print_math_summary():
    """Exibe a funcao matematica escolhida."""

    model = describe_fuel_model(initial_fuel=47, consumption_rate=2, time_units=3)

    print("MODELAGEM MATEMATICA")
    print(f'  - Formula adotada: {model["formula"]}')
    print(f'  - C0 = {model["initial_fuel"]}')
    print(f'  - k = {model["consumption_rate"]}')
    print(f'  - t = {model["time_units"]}')
    print(f'  - Combustivel restante = {model["remaining_fuel"]}')
    print(f'  - Analise: {model["analysis"]}')
    print()


def main():
    print("MGPEB - MODULO DE GERENCIAMENTO DE POUSO E ESTABILIZACAO DE BASE")
    print()

    modules = build_modules()
    environment = build_environment()

    print("CENARIO INICIAL")
    print(f'  - Atmosfera ok: {environment["atmosfera_ok"]}')
    print(f'  - Area livre: {environment["area_livre"]}')
    print(f'  - Tempestade de po: {environment["tempestade_po"]}')
    print(f'  - Vento lateral: {environment["vento_lateral"]}')
    print()

    print_module_list("MODULOS CADASTRADOS", modules)
    print()
    print_search_summary(modules)

    landing_queue = print_sort_summary(modules)
    queue_copy = []
    for module in landing_queue:
        queue_copy.append(module.copy())

    results = process_landing_queue(queue_copy, environment)
    print_decision_summary(results)
    print_waiting_projection(results["waiting"])
    print_math_summary()


if __name__ == "__main__":
    main()
