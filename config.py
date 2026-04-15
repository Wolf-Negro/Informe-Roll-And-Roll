# Roll And Roll Performance Dashboard - Configuration

# 1. Audience Campaign Manual Data
# This section is temporary until Meta Ads API provides reliable follower data.
AUDIENCE_MANUAL_DATA = {
    "followers": 12,
    "cost_per_follower": 1.47,
    "spend": 17.54,
    "label": "Generación de audiencia",
    "status_label": "24/7 Continuo"
}

# 2. Messaging Campaign Config
MESSAGING_CAMPAIGN_NAME = "I | Ventas Mensajes | ABO"

# 3. Creatives / Ads Config
# Maps names to their Facebook Ad IDs and preview links.
ADS_CONFIG = [
    {
        "name": "Video 1",
        "ad_id": "120244811817320702",
        "preview_url": "https://fb.me/adspreview/managedaccount/34HsjpN7eQ62AeM"
    },
    {
        "name": "Video 2",
        "ad_id": "120244859691620702",
        "preview_url": "https://fb.me/adspreview/managedaccount/2opnl46KVFiDayO"
    },
    {
        "name": "Video 3",
        "ad_id": "120244859704250702",
        "preview_url": "https://fb.me/adspreview/managedaccount/y9y2QP7jf1SeFQE"
    },
    {
        "name": "Video 4",
        "ad_id": "120244859714730702",
        "preview_url": "https://fb.me/adspreview/managedaccount/1SeHERUX8K3SnR6"
    }
]

# 4. Strategic Texts
STRATEGIC_READING_MESSAGING = "Esta campaña se enfoca 100% en intención directa de compra. El costo por mensaje se optimiza limitando la pauta al horario de mayor conversión operativa del cliente."
STRATEGIC_READING_AUDIENCE = "Crecimiento de audiencia activa. El objetivo es reducir la barrera de entrada al embudo (Top of Funnel) para generar leads que se cerrarán mediante remarketing orgánico o directo."
