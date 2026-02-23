# Directive: Extrair Top 5 Posts da Semana (r/n8n, r/design)

## Objetivo (Goal)
Buscar os 100 posts mais recentes dos subreddits `r/n8n` e `r/design`, filtrar os que foram criados nos últimos 7 dias e retornar os 5 posts com maior engajamento (soma de score + comentários) de cada um.

## Entradas (Inputs)
- Nenhum input dinâmico por enquanto, os subreddits são fixos no script. Pode ser expandido futuramente.

## Passos de Execução (Execution Steps / Scripts)
1. Execute o script `execution/reddit_extractor.py`.
2. O script fará uma requisição HTTP GET para `https://www.reddit.com/r/{subreddit}/new.json?limit=100`.
3. Os dados brutos opcionais podem ser salvos em `.tmp/reddit_raw_data.json` para histórico ou debug.
4. O script processa e rankeia os 5 melhores.
5. Pega a saída final e a salva em `.tmp/reddit_top_posts.json`.

## Saídas (Outputs)
- **Top Posts JSON:** O resultado final formatado deve ser salvo em `.tmp/reddit_top_posts.json`.

## Casos Extremos e Tratamento de Erros (Edge Cases & Error Handling)
- **Erro 429 (Too Many Requests):** O Reddit está bloqueando o IP por excesso de requisições sem autenticação (Limites de taxa - Rate Limits). 
    - *Solução a Curto Prazo:* Aguardar alguns minutos e tentar novamente. O script já utiliza um `User-Agent` com o nome de um aplicativo para atenuar isso.
    - *Solução a Longo Prazo:* Será necessário criar um aplicativo no Reddit (Preferências -> Apps) e obter autenticação OAuth2 usando a biblioteca `praw`. Registrar essa necessidade e criar uma task para o usuário.
- **Formato ou estrutura JSON ausentes:** Se não retornarem posts, verifique se a URL JSON do Reddit está acessível ou se a biblioteca `requests` obteve um bloqueio `403 Forbidden`. Pode ser bloqueio de Bot pelo Cloudflare do Reddit.
