from flask import Flask, request, jsonify, redirect
from datetime import datetime
from app.models import url_store
from app.utils import is_valid_url, generate_short_code

app = Flask(__name__)

# Health check routes
@app.route('/')
def health_check():
    return jsonify({
        "status": "healthy",
        "service": "URL Shortener API"
    })

@app.route('/api/health')
def api_health():
    return jsonify({
        "status": "ok",
        "message": "URL Shortener API is running"
    })

# POST /api/shorten - Shorten URL
@app.route('/api/shorten', methods=['POST'])
def shorten_url():
    data = request.get_json()
    original_url = data.get('url')

    if not original_url or not is_valid_url(original_url):
        return jsonify({'error': 'Invalid URL'}), 400

    # Generate unique short code
    short_code = generate_short_code()
    while short_code in url_store:
        short_code = generate_short_code()

    url_store[short_code] = {
        'url': original_url,
        'created_at': datetime.utcnow(),
        'clicks': 0
    }

    return jsonify({
        'short_code': short_code,
        'short_url': f'http://localhost:5000/{short_code}'
    }), 201

# GET /<short_code> - Redirect
@app.route('/<short_code>', methods=['GET'])
def redirect_url(short_code):
    entry = url_store.get(short_code)
    if not entry:
        return jsonify({'error': 'Short code not found'}), 404

    entry['clicks'] += 1
    return redirect(entry['url'])

# GET /api/stats/<short_code> - Analytics
@app.route('/api/stats/<short_code>', methods=['GET'])
def get_stats(short_code):
    entry = url_store.get(short_code)
    if not entry:
        return jsonify({'error': 'Short code not found'}), 404

    return jsonify({
        'url': entry['url'],
        'clicks': entry['clicks'],
        'created_at': entry['created_at'].isoformat()
    })
