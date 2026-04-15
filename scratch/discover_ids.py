import os
import requests
import json
from dotenv import load_dotenv

load_dotenv()

token = os.getenv('META_ACCESS_TOKEN')
ad_account_id = os.getenv('META_AD_ACCOUNT_ID', '1625156218720089')
api_version = 'v19.0'
base_url = f'https://graph.facebook.com/{api_version}'

def discover():
    # 1. Get Campaigns
    url = f"{base_url}/act_{ad_account_id}/campaigns"
    params = {
        'access_token': token,
        'fields': 'name,status',
        'limit': 100
    }
    resp = requests.get(url, params=params).json()
    campaigns = resp.get('data', [])
    
    target_campaign = None
    for c in campaigns:
        print(f"Found Campaign: {c['name']} (ID: {c['id']})")
        if c['name'] == 'I | Ventas Mensajes | ABO':
            target_campaign = c
            
    if not target_campaign:
        print("\nTarget campaign 'I | Ventas Mensajes | ABO' not found.")
        return

    print(f"\n--- Investigating Ads for: {target_campaign['name']} ---")
    
    # 2. Get Ads for this campaign
    ads_url = f"{base_url}/{target_campaign['id']}/ads"
    ads_params = {
        'access_token': token,
        'fields': 'name,status,preview_shareable_link',
        'limit': 50
    }
    ads_resp = requests.get(ads_url, params=ads_params).json()
    ads = ads_resp.get('data', [])
    
    for ad in ads:
        print(f"Ad Name: {ad['name']}")
        print(f"Ad ID: {ad['id']}")
        # print(f"Preview: {ad.get('preview_shareable_link')}")
        
    # 3. Get Insights for those ads to see action types
    if ads:
        print("\n--- Insights Example for First Ad ---")
        ins_url = f"{base_url}/{ads[0]['id']}/insights"
        ins_params = {
            'access_token': token,
            'fields': 'spend,actions,action_values,cost_per_action_type',
            'date_preset': 'this_month'
        }
        ins_resp = requests.get(ins_url, params=ins_params).json()
        print(json.dumps(ins_resp, indent=2))

if __name__ == "__main__":
    discover()
