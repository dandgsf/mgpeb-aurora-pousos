# Relatório Técnico - MGPEB

<small>Repositório do projeto completo: [github.com/dandgsf/mgpeb-aurora-pousos](https://github.com/dandgsf/mgpeb-aurora-pousos).</small>

## 1. Introdução

O MGPEB, Módulo de Gerenciamento de Pouso e Estabilização de Base, foi projetado para a missão **Aurora Siger** com o objetivo de organizar o pouso dos módulos iniciais da colônia marciana. O sistema simula a análise de condições operacionais, a reorganização da fila de pouso, a classificação dos módulos por estado e a produção de registros técnicos para auditoria.

O protótipo foi desenvolvido em consonância com os conteúdos estudados até a **Fase 02**:

- lógica booleana e portas lógicas;
- estruturas de seleção e repetição em Python;
- estruturas lineares;
- algoritmos clássicos de busca e ordenação;
- modelagem matemática por função;
- história e evolução da computação;
- princípios ESG.

## 2. Cenário de pouso e módulos definidos

O cenário considera o início das operações da base **Aurora Siger** em Marte. Os módulos foram definidos para garantir sobrevivência, energia, comunicação, habitação, logística e pesquisa científica.

### Módulos cadastrados

| ID | Tipo | Prioridade | Combustível | Massa | Criticidade | Chegada | Sensores |
| --- | --- | --- | --- | --- | --- | --- | --- |
| MED-01 | suporte médico | 5 | 24 | 1400 | 5 | 09:58 | OK |
| ENE-02 | energia | 5 | 47 | 2100 | 5 | 10:00 | OK |
| COM-03 | comunicação | 4 | 44 | 1500 | 5 | 10:03 | OK |
| HAB-04 | habitação | 4 | 62 | 1850 | 5 | 10:05 | OK |
| LOG-05 | logística | 4 | 31 | 2300 | 4 | 10:08 | FALHA |
| LAB-06 | laboratório científico | 3 | 55 | 1600 | 4 | 10:12 | OK |

### Condições ambientais simuladas

- atmosfera segura;
- área de pouso livre;
- vento lateral dentro do limite operacional;
- ausência de tempestade de poeira marciana no momento do pouso.

Durante a simulação, o MGPEB fecha temporariamente a área de pouso após quatro aterrissagens consecutivas. Essa decisão representa uma etapa de reorganização operacional e permite demonstrar, no protótipo, o comportamento da lista de espera.

## 3. Regras de decisão e portas lógicas

A regra principal do MGPEB foi escrita com base em entradas booleanas diretamente conectadas ao cenário operacional.

### Variáveis booleanas

- `fuel_ok`: o módulo possui combustível mínimo para um pouso regular;
- `atmosphere_ok`: a atmosfera está em condições operacionais seguras e não há tempestade de poeira;
- `wind_ok`: o vento lateral está dentro do limite operacional, obedecendo à regra `vento_lateral <= limite_vento`;
- `area_free`: a área de pouso está disponível;
- `sensors_ok`: os sensores do módulo estão íntegros e confiáveis;
- `emergency_priority`: o módulo tem prioridade máxima e combustível mínimo para um pouso emergencial.

### Expressão booleana principal

```text
AUTORIZAR = (SENSORES_OK AND AREA_LIVRE AND ATMOSFERA_OK AND VENTO_OK)
            AND
            (COMBUSTIVEL_OK OR PRIORIDADE_EMERGENCIAL)
```

Leitura da regra:

- o sistema exige sensores íntegros, área livre, atmosfera segura e vento lateral aceitável;
- além disso, o módulo precisa ter combustível regular;
- se não tiver combustível regular, ainda pode pousar em regime emergencial, desde que seja crítico e de prioridade máxima.

### Diagrama lógico

![Diagrama lógico do MGPEB](../assets/diagrama_logico_mgpeb.svg)

O diagrama representa visualmente como as portas AND e OR são combinadas para autorizar ou adiar o pouso de um módulo. Para evitar ambiguidade visual, as quatro condições operacionais foram decompostas em portas AND binárias equivalentes: sensores e área livre formam o primeiro bloco, atmosfera e vento formam o segundo bloco, e os dois resultados alimentam a AND operacional.

### Relação com estruturas condicionais

No código, a expressão booleana é aplicada com `if`, `elif` e `else`:

- `AUTORIZADO`: pouso liberado;
- `ESPERA`: pouso adiado por ambiente, vento lateral ou indisponibilidade da área;
- `ALERTA`: sensores falhos ou combustível inadequado sem exceção emergencial.

## 4. Estruturas de dados utilizadas

O protótipo foi organizado com estruturas lineares simples:

- lista principal de módulos;
- fila principal de pouso;
- lista de módulos pousados;
- lista de módulos em espera;
- lista de módulos em alerta;
- pilha de alertas recentes.

Essa escolha atende ao enunciado e também respeita a lógica de sistemas embarcados: estruturas simples, previsíveis e de baixo custo computacional.

O detalhamento completo está no anexo de estruturas de dados do projeto.

## 5. Algoritmos de busca e ordenação

O MGPEB utiliza algoritmos clássicos estudados na disciplina, implementados manualmente.

### Buscas lineares

- menor combustível;
- maior prioridade;
- busca por tipo de módulo.

Justificativa: como o conjunto de módulos é pequeno, a busca linear é suficiente, clara e coerente com o escopo do projeto.

### Ordenações

- `bubble sort` por prioridade;
- `insertion sort` por horário de chegada;
- `selection sort` por combustível.

Justificativa: os algoritmos foram escolhidos por valor didático e por aderência ao conteúdo visto até a **Fase 02**. O objetivo principal não é obter desempenho máximo, mas demonstrar compreensão estrutural e rastreabilidade do processo.

## 6. Modelagem matemática aplicada

Foi escolhida uma função linear para representar a perda de combustível durante a espera por uma nova janela de pouso.

### Fórmula

```text
C(t) = C0 - k * t
```

Onde:

- `C(t)` é o combustível restante;
- `C0` é o combustível inicial;
- `k` é a taxa de consumo por unidade de tempo;
- `t` é o tempo de espera.

### Exemplo aplicado

Se um módulo possui `47` unidades de combustível, com taxa de consumo `2` por ciclo e espera `3` ciclos:

```text
C(3) = 47 - 2 * 3 = 41
```

### Análise qualitativa

- quando `t` aumenta, `C(t)` diminui;
- quando `k` aumenta, a perda de combustível fica mais intensa;
- quando `C0` é maior, o módulo suporta mais tempo em espera.

### Relação com o MGPEB

Essa modelagem ajuda a justificar por que o sistema não pode adiar indefinidamente determinados módulos. Um módulo em espera continua consumindo recursos e pode se tornar um caso crítico se a fila não for reorganizada a tempo.

## 7. Contextualização histórica e arquitetural

O MGPEB foi pensado à luz da evolução da computação, desde as primeiras máquinas de cálculo até os sistemas embarcados modernos. A história mostra uma progressão importante:

- máquinas mecânicas e eletromecânicas;
- válvulas e primeiros computadores de propósito geral;
- transistores;
- circuitos integrados;
- microprocessadores;
- sistemas embarcados de alta confiabilidade.

Em uma missão em Marte, há restrições típicas:

- memória limitada;
- energia limitada;
- necessidade de alta confiabilidade;
- tolerância à radiação;
- dificuldade de manutenção física.

Essas restrições influenciam diretamente o projeto do MGPEB. Por isso foram adotadas soluções simples:

- estruturas lineares fáceis de auditar;
- algoritmos clássicos compreensíveis;
- funções pequenas e separadas;
- regra booleana explícita.

Do ponto de vista de engenharia, essa abordagem é consistente com sistemas críticos, nos quais previsibilidade e clareza valem mais do que complexidade desnecessária.

## 8. Reflexão ESG e governança

O pouso em Marte não deve ser pensado apenas como um problema técnico. Também envolve responsabilidade ambiental, social e de governança.

### Ambiental

- escolher áreas de pouso que minimizem alterações desnecessárias no solo marciano;
- limitar o tráfego simultâneo para reduzir o risco de dispersão de poeira e danos operacionais;
- tratar energia e resíduos como recursos críticos da colônia.

### Social

- priorizar módulos que sustentam a vida e o bem-estar coletivo;
- garantir critérios claros para decidir entre habitação, energia, saúde e pesquisa;
- registrar justificativas de prioridade para evitar arbitrariedade.

### Governança

- manter regras de decisão transparentes;
- registrar alertas e motivos de adiamento;
- permitir auditoria das escolhas feitas pelo sistema.

No contexto do MGPEB, governança significa que o sistema não apenas decide, mas também explica por que decidiu.

## 9. Conclusão

O MGPEB proposto atende ao enunciado ao integrar modelagem de dados, lógica booleana, estruturas lineares, algoritmos de busca e ordenação, função matemática, contextualização histórica e reflexão ESG. O projeto foi mantido deliberadamente simples para preservar aderência ao conteúdo estudado e reforçar a ideia central da disciplina: um bom sistema computacional depende de modelagem correta, justificativa técnica e clareza na implementação.
