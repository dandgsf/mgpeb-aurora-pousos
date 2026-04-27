# MGPEB - Módulo de Gerenciamento de Pouso e Estabilização de Base

Projeto da **Fase 02** da missão **Aurora Siger**. Este repositório contém um protótipo em Python e a documentação técnica de apoio para o MGPEB, em conformidade com o enunciado em [mgpeb_instructions.md](./mgpeb_instructions.md).

Repositório do projeto completo: [github.com/dandgsf/mgpeb-aurora-pousos](https://github.com/dandgsf/mgpeb-aurora-pousos).

## Objetivos

- Modelar o cenário de pouso dos módulos da base **Aurora Siger**.
- Organizar os módulos com listas, fila e pilha.
- Aplicar regras booleanas para autorizar ou adiar pousos.
- Usar algoritmos de busca e ordenação ensinados na disciplina.
- Relacionar a decisão operacional com uma função matemática.
- Registrar fundamentação histórica e reflexão ESG.

## Estrutura

```text
mgpeb-aurora-pousos/
  assets/
    diagrama_logico_mgpeb.svg
    execution_output.txt
  docs/
  report/
  src/
    algorithms.py
    data.py
    logic.py
    main.py
    math_models.py
    __init__.py
  README.md
  mgpeb_instructions.md
```

## Como executar

```powershell
python -m src.main
```

## Arquivos principais

- Protótipo executável: [src/main.py](./src/main.py)
- Regras lógicas: [src/logic.py](./src/logic.py)
- Busca e ordenação: [src/algorithms.py](./src/algorithms.py)
- Dados-base da simulação: [src/data.py](./src/data.py)
- Função matemática: [src/math_models.py](./src/math_models.py)
- Relatório técnico em Markdown: [report/relatorio_mgpeb.md](./report/relatorio_mgpeb.md)
- Relatório técnico em PDF: [report/relatorio_mgpeb.pdf](./report/relatorio_mgpeb.pdf)
- Anexo de estruturas: [docs/anexo_estruturas_de_dados.md](./docs/anexo_estruturas_de_dados.md)
- Diagrama lógico em imagem: [assets/diagrama_logico_mgpeb.svg](./assets/diagrama_logico_mgpeb.svg)
- Arquivo Figma de apoio visual do relatório **Aurora Siger**: [MGPEB **Aurora Siger** - Relatório Visual](https://www.figma.com/design/BJb3qKZk8rTbJbty1GXPcU)
