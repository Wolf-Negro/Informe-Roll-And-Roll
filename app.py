import os
from flask import Flask, render_template, jsonify, request
from services.meta_ads import MetaAdsService
from dotenv import load_dotenv
import config

load_dotenv()

app = Flask(__name__)
meta_service = MetaAdsService()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/data')
def get_data():
    try:
        date_preset = request.args.get('date_preset', 'this_month')
        
        # 1. Real Messaging Data
        messaging_data = meta_service.get_campaign_insights(date_preset=date_preset)
        
        # 2. Real Ads Performance
        ads_performance = meta_service.get_ads_performance(date_preset=date_preset)
        
        # 3. Hybrid Response
        response = {
            "audience": config.AUDIENCE_MANUAL_DATA,
            "messaging": messaging_data,
            "creatives": ads_performance,
            "config": {
                "strategic_reading_messaging": config.STRATEGIC_READING_MESSAGING,
                "strategic_reading_audience": config.STRATEGIC_READING_AUDIENCE
            }
        }
        
        return jsonify(response)
    except ValueError as e:
        return jsonify({'error': str(e)}), 401
    except Exception as e:
        print(f"Error in /api/data: {e}")
        return jsonify({'error': 'Error interno al consultar Meta Ads API.'}), 500

if __name__ == '__main__':
    port = int(os.getenv('PORT', 5000))
    debug = os.getenv('FLASK_DEBUG', 'true').lower() == 'true'
    app.run(host='0.0.0.0', port=port, debug=debug)

