document.addEventListener('DOMContentLoaded', () => {
    const refreshBtn = document.getElementById('refreshBtn');
    const datePreset = document.getElementById('datePreset');
    const loading = document.getElementById('loading');
    const errorBox = document.getElementById('errorBox');
    const errorMsg = document.getElementById('errorMsg');
    const dashboardContent = document.getElementById('dashboardContent');

    let chartSpend = null;
    let chartResults = null;

    const currencyFormatter = new Intl.NumberFormat('en-US', {
        style: 'currency',
        currency: 'PEN',
        minimumFractionDigits: 2
    });

    const fetchData = async () => {
        loading.classList.remove('hidden');
        errorBox.classList.add('hidden');
        dashboardContent.style.opacity = '0.3';
        dashboardContent.style.pointerEvents = 'none';

        try {
            const preset = datePreset.value;
            const response = await fetch(`/api/data?date_preset=${preset}`);
            const data = await response.json();
            
            if (!response.ok) {
                throw new Error(data.error || `Error ${response.status}: API fallida.`);
            }
            
            updateUI(data);
            errorBox.classList.add('hidden');
        } catch (error) {
            console.error('Error fetching data:', error);
            errorMsg.textContent = error.message;
            errorBox.classList.remove('hidden');
        } finally {
            loading.classList.add('hidden');
            dashboardContent.style.opacity = '1';
            dashboardContent.style.pointerEvents = 'auto';
        }
    };

    const updateUI = (data) => {
        // 1. Audience (Manual)
        document.getElementById('audFollowers').textContent = data.audience.followers.toLocaleString();
        document.getElementById('audSpend').textContent = currencyFormatter.format(data.audience.spend);
        document.getElementById('audCPA').textContent = currencyFormatter.format(data.audience.cost_per_follower);
        document.getElementById('audText').textContent = data.config.strategic_reading_audience;

        // 2. Messaging (Real API)
        const msg = data.messaging;
        if (msg.error) {
            document.getElementById('msgStatus').textContent = 'ERROR API';
            document.getElementById('msgStatus').style.color = 'var(--error)';
        } else {
            document.getElementById('msgTotal').textContent = msg.summary.messages;
            document.getElementById('msgSpend').textContent = currencyFormatter.format(msg.summary.spend);
            document.getElementById('msgCPA').textContent = currencyFormatter.format(msg.summary.cpa);
            
            // Calculate Daily Avg
            const daysCount = msg.trends.length || 1;
            const avg = msg.summary.messages / daysCount;
            document.getElementById('msgDailyAvg').textContent = avg.toFixed(1);
            
            document.getElementById('msgText').textContent = data.config.strategic_reading_messaging;
            
            initCharts(msg.trends);
        }

        // 3. Creatives (AD Level Real Metrics)
        renderCreatives(data.creatives);
    };

    const renderCreatives = (creatives) => {
        const grid = document.getElementById('creativesGrid');
        grid.innerHTML = '';

        creatives.forEach(ad => {
            const card = document.createElement('div');
            card.className = 'ad-card';
            card.innerHTML = `
                <div class="ad-header">
                    <h3>${ad.name}</h3>
                    <span class="badge" style="background: rgba(255,109,0,0.1); color: var(--primary); font-size: 0.7rem; font-weight: 800; padding: 0.2rem 0.6rem; border-radius: 4px;">ACTIVE</span>
                </div>
                <div class="ad-body">
                    <div class="ad-metrics">
                        <div class="ad-metric">
                            <span class="ad-metric-label">Inversión</span>
                            <span class="ad-metric-value">${currencyFormatter.format(ad.spend)}</span>
                        </div>
                        <div class="ad-metric">
                            <span class="ad-metric-label">Mensajes</span>
                            <span class="ad-metric-value">${ad.messages}</span>
                        </div>
                        <div class="ad-metric">
                            <span class="ad-metric-label">Costo x Msj</span>
                            <span class="ad-metric-value">${currencyFormatter.format(ad.cpa)}</span>
                        </div>
                        <div class="ad-metric">
                            <span class="ad-metric-label">CTR</span>
                            <span class="ad-metric-value">${ad.ctr.toFixed(2)}%</span>
                        </div>
                    </div>
                </div>
                <div class="ad-footer">
                    <a href="${ad.preview_url}" target="_blank" class="btn-view">Ver anuncio</a>
                </div>
            `;
            grid.appendChild(card);
        });
    };

    const initCharts = (trends) => {
        const labels = trends.map(t => {
            const date = new Date(t.date);
            return date.toLocaleDateString('es-ES', { day: 'numeric', month: 'short' });
        });
        
        const spendData = trends.map(t => t.spend);
        const resultsData = trends.map(t => t.messages);

        if (chartSpend) chartSpend.destroy();
        if (chartResults) chartResults.destroy();

        const commonOptions = {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: { display: false }
            },
            scales: {
                y: {
                    grid: { color: 'rgba(255,255,255,0.05)' },
                    ticks: { color: '#666', font: { size: 10 } }
                },
                x: {
                    grid: { display: false },
                    ticks: { color: '#666', font: { size: 10 } }
                }
            }
        };

        const ctxSpend = document.getElementById('chartSpend').getContext('2d');
        chartSpend = new Chart(ctxSpend, {
            type: 'line',
            data: {
                labels: labels,
                datasets: [{
                    data: spendData,
                    borderColor: '#FF6D00',
                    backgroundColor: 'rgba(255,109,0,0.1)',
                    fill: true,
                    tension: 0.4,
                    pointRadius: 2
                }]
            },
            options: commonOptions
        });

        const ctxResults = document.getElementById('chartResults').getContext('2d');
        chartResults = new Chart(ctxResults, {
            type: 'bar',
            data: {
                labels: labels,
                datasets: [{
                    data: resultsData,
                    backgroundColor: '#00E676',
                    borderRadius: 4
                }]
            },
            options: commonOptions
        });
    };

    refreshBtn.addEventListener('click', fetchData);
    datePreset.addEventListener('change', fetchData);

    // Initial load
    fetchData();
});
