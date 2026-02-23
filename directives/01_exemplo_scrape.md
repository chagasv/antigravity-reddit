# Directive: Extrair Dados de Site (Exemplo)

## Objetivo (Goal)
Extrair o título e o texto principal de uma URL específica de forma confiável.

## Entradas (Inputs)
- **`TARGET_URL`**: A URL completa do site que deve ser raspado (scraped).

## Passos de Execução (Execution Steps / Scripts)
1. Execute o script `execution/scrape_single_site.py` passando `TARGET_URL` como argumento.
2. Leia o arquivo JSON resultante para validar se os campos `title` e `content` foram preenchidos corretamente.

## Saídas (Outputs)
- O resultado deve ser salvo como um arquivo JSON em `.tmp/scraped_data.json`.

## Casos Extremos e Tratamento de Erros (Edge Cases & Error Handling)
- **Bloqueio (HTTP 403 Forbidden):** O site pode estar bloqueando a requisição. Atualize os cabeçalhos (headers) no script Python para emular um navegador real ou notifique o usuário para usar proxies.
- **Timeout (Esgotamento de Tempo):** Tente novamente até 3 vezes com um tempo de espera (backoff) exponencial.
- **Estrutura da página mudou:** Se o script retornar campos vazios com status 200, a estrutura do HTML mudou. Verifique o HTML da página, atualize os seletores CSS no script e tente novamente. Adicione as mudanças a esta diretiva!
