# Directive: [Nome da Tarefa/SOP]

## Objetivo (Goal)
[Descreva qual é o objetivo principal desta tarefa e o que deve ser alcançado no final.]

## Entradas (Inputs)
- **[Nome da Entrada 1]:** [Descrição do que é, ex: URL do site, termo de busca, caminho do arquivo]
- **[Nome da Entrada 2]:** [Descrição]

## Passos de Execução (Execution Steps / Scripts)
Descreva as etapas ou quais scripts Python em `execution/` devem ser chamados.
1. Chame o script `execution/[nome_do_script].py` utilizando as entradas fornecidas.
2. [Próximo passo, ex: pegue a saída e faça X]

## Saídas (Outputs)
- **[Nome da Saída 1]:** [Onde o resultado será salvo, ex: arquivo em `.tmp/dados.json` ou Planilha do Google]

## Casos Extremos e Tratamento de Erros (Edge Cases & Error Handling)
- **Se ocorrer o Erro [X]:** [Como o Agente deve proceder, ex: tentar novamente, informar o usuário]
- **Se houver limite de taxa (Rate Limit):** [Ex: Aguarde 60 segundos e refaça a chamada]
