import os
import requests
import json
from dotenv import load_dotenv

load_dotenv()

token = os.getenv('META_ACCESS_TOKEN')
acc_id = os.getenv('META_AD_ACCOUNT_ID', '1625156218720089')
api_version = 'v19.0'
base_url = f'https://graph.facebook.com/{api_version}'

def research():
    # 1. Get campaign ID
    c_url = f"{base_url}/act_{acc_id}/campaigns"
    c_params = {
        'access_token': token,
        'fields': 'name,id',
        'limit': 150
    }
    resp = requests.get(c_url, params=c_params).json()
    campaigns = resp.get('data', [])
    
    target = 'I | Visitas IG'
    camp = next((c for c in campaigns if c['name'] == target), None)
    
    if not camp:
        print(f"Campaign '{target}' not found.")
        return

    print(f"Found Campaign: {camp['name']} ({camp['id']})")

    # 2. Get Insights with broad actions
    i_url = f"{base_url}/{camp['id']}/insights"
    i_params = {
        'access_token': token,
        'fields': 'spend,actions,cost_per_action_type,cost_per_inline_post_engagement',
        'date_preset': 'this_month'
    }
    
    ins_resp = requests.get(i_url, params=i_params).json()
    data = ins_resp.get('data', [])
    
    if not data:
        print("No insights found for this month.")
        return

    print("INSIGHTS DATA:")
    print(json.dumps(data, indent=2))

if __name__ == "__main__":
    research()
