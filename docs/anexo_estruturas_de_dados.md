# Anexo de Estruturas de Dados do MGPEB

## Visão geral

O MGPEB foi modelado com estruturas lineares porque o enunciado exige uma solução coerente com os conteúdos estudados até a **Fase 02**. O sistema utiliza listas, fila e pilha para representar o fluxo operacional dos módulos de pouso da missão **Aurora Siger**.

## 1. Lista principal de módulos

A lista principal armazena todos os módulos cadastrados para a simulação. Ela funciona como a base de consulta do sistema.

Exemplos de uso:

- cadastro inicial dos módulos;
- busca por menor nível de combustível;
- busca por maior prioridade;
- busca por tipo de carga.

Exemplo concreto:

```python
modules = build_modules()
lowest_fuel = search_lowest_fuel(modules)
```

Justificativa: a lista é adequada quando o objetivo é percorrer todos os elementos, comparar atributos e produzir novas listas ordenadas.

## 2. Fila principal de pouso

A fila representa a sequência operacional dos módulos que aguardam autorização de pouso.

No protótipo, a fila é implementada com uma lista simples:

```python
landing_queue = bubble_sort_by_priority(modules)
module = landing_queue.pop(0)
```

Justificativa:

- quem está na frente da fila é processado primeiro;
- o sistema remove o próximo módulo pela frente da estrutura;
- a fila respeita a ideia de processamento ordenado de eventos.

No MGPEB, a fila principal é reorganizada antes do processamento para refletir as prioridades operacionais.

## 3. Lista de módulos pousados

Os módulos autorizados são enviados para uma lista de pousados.

```python
landed.append(module)
```

Justificativa: essa lista registra quais elementos já passaram pelo processo com sucesso e serve para o controle de infraestrutura da base.

## 4. Lista de módulos em espera

Quando a decisão do sistema é `ESPERA`, o módulo não é descartado. Ele é enviado para uma lista própria.

```python
waiting.append(module)
```

Justificativa: o módulo continua ativo no sistema, mas aguarda uma nova janela de pouso. Depois disso, seu combustível pode ser reavaliado pela função linear escolhida.

## 5. Lista de módulos em alerta

Quando há falha de sensores ou combustível insuficiente sem prioridade emergencial, o módulo é movido para uma lista de alerta.

```python
alert_modules.append(module)
```

Justificativa: separar módulos em alerta facilita auditoria, tomada de decisão e rastreamento de risco.

## 6. Pilha de alertas

O MGPEB registra os eventos críticos em uma pilha.

```python
alert_stack.append("LOG-05: alerta critico")
last_alert = alert_stack.pop()
```

Justificativa:

- a pilha segue a lógica LIFO;
- o evento mais recente é o primeiro a ser analisado;
- essa estrutura é adequada para sistemas que precisam priorizar a ocorrência crítica mais recente.

## Conclusão

As estruturas escolhidas não foram usadas apenas para cumprir formalmente o enunciado. Cada uma delas representa uma necessidade operacional distinta do MGPEB:

- lista para cadastrar e consultar;
- fila para processar pousos;
- listas auxiliares para classificar estados;
- pilha para registrar alertas recentes.

Essa organização reforça a relação entre estrutura de dados e comportamento do sistema.
