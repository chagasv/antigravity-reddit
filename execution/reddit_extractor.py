import requests
import json
import os
import time
import logging
from datetime import datetime, timedelta, timezone

# Configuração de diretórios e logs
BASE_DIR = os.path.dirname(os.path.dirname(__file__)) if '__file__' in locals() else os.getcwd()
TMP_DIR = os.path.join(BASE_DIR, '.tmp')
os.makedirs(TMP_DIR, exist_ok=True)

# Logs
LOG_FILE = os.path.join(TMP_DIR, 'automations.log')
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - [%(name)s] - %(message)s',
    handlers=[
        logging.FileHandler(LOG_FILE, encoding='utf-8'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger("RedditExtractor")

# Arquivos de saída
RAW_DATA_FILE = os.path.join(TMP_DIR, 'reddit_raw_data.json')
TOP_POSTS_FILE = os.path.join(TMP_DIR, 'reddit_top_posts.json')

SUBREDDITS = ['n8n', 'design']
LIMIT = 100
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36 AntigravityDataExtractor/1.0'
}

def fetch_recent_posts(subreddit):
    """Busca os 100 posts mais recentes de um subreddit via API JSON aberta."""
    url = f"https://www.reddit.com/r/{subreddit}/new.json?limit={LIMIT}"
    
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.HTTPError as e:
        logger.error(f"Erro HTTP ao buscar {subreddit}: {e}")
        logger.error(f"Status Code: {response.status_code}. Response: {response.text[:200]}")
        return None
    except Exception as e:
        logger.error(f"Erro inesperado ao buscar {subreddit}: {e}")
        return None

def process_subreddit_data(raw_data, subreddit):
    """Filtra posts dos últimos 7 dias e retorna os Top 5 por engajamento."""
    if not raw_data or 'data' not in raw_data or 'children' not in raw_data['data']:
        logger.warning(f"Dados inválidos ou vazios recebidos para r/{subreddit}.")
        return []

    posts = raw_data['data']['children']
    
    seven_days_ago = datetime.now(timezone.utc) - timedelta(days=7)
    seven_days_ago_ts = seven_days_ago.timestamp()

    valid_posts = []

    for post_wrapper in posts:
        post = post_wrapper.get('data', {})
        
        if 'created_utc' not in post:
            continue
            
        if post['created_utc'] < seven_days_ago_ts:
            continue
            
        score = post.get('score', 0)
        num_comments = post.get('num_comments', 0)
        engagement = score + num_comments
        
        created_date = datetime.fromtimestamp(post['created_utc'], tz=timezone.utc).strftime('%Y-%m-%d %H:%M:%S')

        valid_posts.append({
            'title': post.get('title', 'Sem título'),
            'url': f"https://reddit.com{post.get('permalink', '')}",
            'score': score,
            'num_comments': num_comments,
            'engagement': engagement,
            'created_at': created_date,
            'subreddit': subreddit
        })

    valid_posts.sort(key=lambda x: x['engagement'], reverse=True)
    return valid_posts[:5]

def main():
    logger.info("Iniciando extração do Reddit...")
    all_raw_data = {}
    top_posts_results = {}

    for sub in SUBREDDITS:
        logger.info(f"Processando r/{sub}...")
        
        raw_data = fetch_recent_posts(sub)
        if raw_data:
            all_raw_data[sub] = raw_data
            top_5 = process_subreddit_data(raw_data, sub)
            top_posts_results[sub] = top_5
            logger.info(f"Encontrados e processados {len(top_5)} posts (Top 5) para r/{sub}.")
        else:
            logger.warning(f"Não foi possível processar r/{sub} devido a erros na busca.")
            top_posts_results[sub] = []
            
        time.sleep(2)

    with open(RAW_DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(all_raw_data, f, ensure_ascii=False, indent=2)
    logger.info(f"Dados brutos salvos em: {RAW_DATA_FILE}")

    with open(TOP_POSTS_FILE, 'w', encoding='utf-8') as f:
        json.dump(top_posts_results, f, ensure_ascii=False, indent=2)
    logger.info(f"Top posts salvos com sucesso em: {TOP_POSTS_FILE}")
    logger.info("Extração concluída com sucesso.")

if __name__ == "__main__":
    main()
