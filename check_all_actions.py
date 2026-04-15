import os
import requests
import json
from dotenv import load_dotenv

load_dotenv()

token = os.getenv('META_ACCESS_TOKEN')
camp_id = '120245152474210702'
api_version = 'v19.0'
base_url = f'https://graph.facebook.com/{api_version}'

def check():
    url = f"{base_url}/{camp_id}/insights"
    params = {
        'access_token': token,
        'fields': 'spend,actions,action_values,cost_per_action_type',
        'date_preset': 'this_month'
    }
    
    resp = requests.get(url, params=params).json()
    data = resp.get('data', [])
    
    if not data:
        print("No data found.")
        return

    print(f"SPEND: {data[0].get('spend')}")
    print("\nALL ACTIONS FOUND:")
    actions = data[0].get('actions', [])
    for a in actions:
        print(f" - {a['action_type']}: {a['value']}")
        
    print("\nCOST PER ACTION TYPE:")
    costs = data[0].get('cost_per_action_type', [])
    for c in costs:
        print(f" - {c['action_type']}: {c['value']}")

if __name__ == "__main__":
    check()
