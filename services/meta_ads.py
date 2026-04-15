import os
import requests
import json
from datetime import datetime, timedelta
from dotenv import load_dotenv

load_dotenv()

import os
import requests
import json
from datetime import datetime, timedelta
from dotenv import load_dotenv
import config

load_dotenv()

class MetaAdsService:
    def __init__(self):
        self.access_token = os.getenv('META_ACCESS_TOKEN')
        self.ad_account_id = os.getenv('META_AD_ACCOUNT_ID')
        self.api_version = 'v19.0'
        self.base_url = f'https://graph.facebook.com/{self.api_version}'

    def _get_messaging_count(self, actions):
        """Helper to extract messages correctly."""
        msg_types = [
            'onsite_conversion.messaging_conversation_started_7d',
            'messaging_conversation_started_7d',
            'onsite_conversion.messaging_first_reply'
        ]
        total = 0
        for action in actions:
            if action['action_type'] in msg_types:
                # We take the first one found as they usually overlap or reflect the same core metric
                return int(action['value'])
        return 0

    def get_campaign_insights(self, date_preset='this_month'):
        """Fetches summary and daily trends for the messaging campaign."""
        load_dotenv(override=True)
        self.access_token = os.getenv('META_ACCESS_TOKEN')
        
        # 1. Get Campaign ID
        camp_url = f"{self.base_url}/act_{self.ad_account_id}/campaigns"
        params = {
            'access_token': self.access_token,
            'fields': 'name,status',
            'limit': 100
        }
        try:
            resp = requests.get(camp_url, params=params).json()
            campaigns = resp.get('data', [])
            target = next((c for c in campaigns if c['name'] == config.MESSAGING_CAMPAIGN_NAME), None)
            
            if not target:
                return {"error": f"Campaña '{config.MESSAGING_CAMPAIGN_NAME}' no encontrada."}

            campaign_id = target['id']
            
            # 2. Get Overall Summary
            summary_url = f"{self.base_url}/{campaign_id}/insights"
            summary_params = {
                'access_token': self.access_token,
                'fields': 'spend,actions,impressions',
                'date_preset': date_preset
            }
            summary_resp = requests.get(summary_url, params=summary_params).json()
            summary_data = summary_resp.get('data', [{}])[0]
            
            # 3. Get Daily Trends (time_increment=1)
            trends_params = summary_params.copy()
            trends_params['time_increment'] = 1
            trends_resp = requests.get(summary_url, params=trends_params).json()
            trends_data = trends_resp.get('data', [])

            processed_trends = []
            for day in trends_data:
                msgs = self._get_messaging_count(day.get('actions', []))
                spend = float(day.get('spend', 0))
                processed_trends.append({
                    'date': day['date_start'],
                    'spend': spend,
                    'messages': msgs,
                    'cpa': spend / msgs if msgs > 0 else 0
                })

            total_msgs = self._get_messaging_count(summary_data.get('actions', []))
            total_spend = float(summary_data.get('spend', 0))
            
            return {
                "id": campaign_id,
                "name": config.MESSAGING_CAMPAIGN_NAME,
                "status": target['status'],
                "summary": {
                    "spend": total_spend,
                    "messages": total_msgs,
                    "cpa": total_spend / total_msgs if total_msgs > 0 else 0,
                    "impressions": int(summary_data.get('impressions', 0))
                },
                "trends": processed_trends
            }
        except Exception as e:
            return {"error": str(e)}

    def get_ads_performance(self, date_preset='this_month'):
        """
        Surgical aggregation: Fetches all ads for the targeted messaging campaign
        and groups them by name to provide 'Total Ad' metrics as requested.
        """
        load_dotenv(override=True)
        self.access_token = os.getenv('META_ACCESS_TOKEN')

        # 1. Get Campaign ID first
        camp_url = f"{self.base_url}/act_{self.ad_account_id}/campaigns"
        params = {'access_token': self.access_token, 'fields': 'name', 'limit': 100}
        
        try:
            c_resp = requests.get(camp_url, params=params).json()
            campaigns = c_resp.get('data', [])
            target = next((c for c in campaigns if c['name'] == config.MESSAGING_CAMPAIGN_NAME), None)
            if not target: return []
            campaign_id = target['id']

            # 2. Fetch all AD-level insights for this campaign
            ins_url = f"{self.base_url}/{campaign_id}/insights"
            ins_params = {
                'access_token': self.access_token,
                'level': 'ad',
                'fields': 'ad_name,spend,actions,inline_link_click_ctr,clicks',
                'date_preset': date_preset
            }
            ins_resp = requests.get(ins_url, params=ins_params).json()
            raw_ads_data = ins_resp.get('data', [])

            # 3. Aggregate by Name
            aggregated = {}
            for ad_data in raw_ads_data:
                name = ad_data.get('ad_name')
                if name not in aggregated:
                    aggregated[name] = {
                        "spend": 0.0,
                        "messages": 0,
                        "clicks": 0,
                        "ctr_sum": 0.0, # Will average or take total
                        "count": 0
                    }
                
                stats = aggregated[name]
                stats["spend"] += float(ad_data.get('spend', 0))
                stats["messages"] += self._get_messaging_count(ad_data.get('actions', []))
                stats["clicks"] += int(ad_data.get('clicks', 0))
                stats["ctr_sum"] += float(ad_data.get('inline_link_click_ctr', 0))
                stats["count"] += 1

            # 4. Map back to config and format
            results = []
            for ad_conf in config.ADS_CONFIG:
                name = ad_conf['name']
                stats = aggregated.get(name, {"spend": 0, "messages": 0, "clicks": 0, "ctr_sum": 0, "count": 1})
                
                results.append({
                    "name": name,
                    "preview_url": ad_conf['preview_url'],
                    "spend": stats["spend"],
                    "messages": stats["messages"],
                    "cpa": stats["spend"] / stats["messages"] if stats["messages"] > 0 else 0,
                    "ctr": stats["ctr_sum"] / stats["count"] if stats["count"] > 0 else 0,
                    "clicks": stats["clicks"]
                })
            return results

        except Exception as e:
            print(f"Error in surgical ads fetch: {e}")
            return []

