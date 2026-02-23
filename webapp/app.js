document.addEventListener('DOMContentLoaded', () => {
    const tabs = document.querySelectorAll('.tab-button');
    const postsWrapper = document.getElementById('posts-wrapper');
    const loadingIndicator = document.getElementById('loading');
    const refreshBtn = document.getElementById('refresh-btn');

    let currentData = null;
    let currentTab = 'n8n'; // default tab

    // Fetch local json from .tmp
    async function loadData() {
        loadingIndicator.style.display = 'block';
        postsWrapper.innerHTML = '';

        try {
            // Caminho relativo ao servidor HTTP (rodando na raiz do projeto)
            const response = await fetch('../.tmp/reddit_top_posts.json');

            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }

            const data = await response.json();
            currentData = data;

            renderPosts(currentTab);
        } catch (error) {
            console.error("Erro ao carregar os dados:", error);
            loadingIndicator.innerText = "Erro ao carregar dados. Rode a automação primeiro.";
            loadingIndicator.style.color = "#ff4444";
        }
    }

    function renderPosts(tabName) {
        if (!currentData || !currentData[tabName]) return;

        loadingIndicator.style.display = 'none';
        postsWrapper.innerHTML = '';

        const posts = currentData[tabName];

        if (posts.length === 0) {
            postsWrapper.innerHTML = '<div style="text-align:center; color:#a0a0a0;">Nenhum post encontrado.</div>';
            return;
        }

        posts.forEach(post => {
            const card = document.createElement('a');
            card.className = 'post-card';
            card.href = post.url;
            card.target = '_blank';
            card.rel = 'noopener noreferrer';

            card.innerHTML = `
                <div class="post-title">${post.title}</div>
                <div class="post-meta">
                    <span>
                        <span class="stat-icon">⬆️</span> ${post.score}
                    </span>
                    <span>
                        <span class="stat-icon">💬</span> ${post.num_comments}
                    </span>
                    <span style="margin-left:auto; color: #666;">
                        ${post.created_at.split(' ')[0]}
                    </span>
                </div>
            `;

            postsWrapper.appendChild(card);
        });
    }

    // Tab Event Listeners
    tabs.forEach(tab => {
        tab.addEventListener('click', () => {
            tabs.forEach(t => t.classList.remove('active'));
            tab.classList.add('active');

            currentTab = tab.getAttribute('data-tab');
            renderPosts(currentTab);
        });
    });

    // Refresh Btn Logic
    refreshBtn.addEventListener('click', () => {
        refreshBtn.innerHTML = 'Atualizando...';
        loadData().then(() => {
            setTimeout(() => {
                refreshBtn.innerHTML = 'Atualizar Posts <span class="arrow">→</span>';
            }, 500);
        });
    });

    // Initial load
    loadData();
});
