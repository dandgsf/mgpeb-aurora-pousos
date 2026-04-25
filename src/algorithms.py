"""Algoritmos classicos de busca e ordenacao aplicados ao MGPEB."""


def clone_modules(modules):
    """Cria uma copia simples da lista de modulos."""

    copied_modules = []
    for module in modules:
        copied_modules.append(module.copy())
    return copied_modules


def search_lowest_fuel(modules):
    """Busca linear pelo modulo com menor nivel de combustivel."""

    if not modules:
        return None

    lowest = modules[0]
    for module in modules:
        if module["combustivel"] < lowest["combustivel"]:
            lowest = module
    return lowest


def search_highest_priority(modules):
    """Busca linear pelo modulo de maior prioridade."""

    if not modules:
        return None

    highest = modules[0]
    for module in modules:
        if module["prioridade"] > highest["prioridade"]:
            highest = module
    return highest


def search_by_type(modules, module_type):
    """Busca linear por tipo de modulo."""

    found_modules = []
    for module in modules:
        if module["tipo"] == module_type:
            found_modules.append(module)
    return found_modules


def bubble_sort_by_priority(modules):
    """Ordena por prioridade decrescente usando bubble sort."""

    ordered_modules = clone_modules(modules)
    total = len(ordered_modules)

    for i in range(total):
        for j in range(0, total - i - 1):
            left = ordered_modules[j]
            right = ordered_modules[j + 1]

            left_key = (left["prioridade"], left["criticidade"])
            right_key = (right["prioridade"], right["criticidade"])

            if left_key < right_key:
                ordered_modules[j], ordered_modules[j + 1] = right, left

    return ordered_modules


def insertion_sort_by_arrival(modules):
    """Ordena por horario estimado de chegada usando insertion sort."""

    ordered_modules = clone_modules(modules)

    for i in range(1, len(ordered_modules)):
        current = ordered_modules[i]
        j = i - 1

        while j >= 0 and ordered_modules[j]["tempo_chegada"] > current["tempo_chegada"]:
            ordered_modules[j + 1] = ordered_modules[j]
            j -= 1

        ordered_modules[j + 1] = current

    return ordered_modules


def selection_sort_by_fuel(modules):
    """Ordena por combustivel crescente usando selection sort."""

    ordered_modules = clone_modules(modules)
    total = len(ordered_modules)

    for i in range(total):
        minimum_index = i
        for j in range(i + 1, total):
            if ordered_modules[j]["combustivel"] < ordered_modules[minimum_index]["combustivel"]:
                minimum_index = j

        ordered_modules[i], ordered_modules[minimum_index] = (
            ordered_modules[minimum_index],
            ordered_modules[i],
        )

    return ordered_modules
