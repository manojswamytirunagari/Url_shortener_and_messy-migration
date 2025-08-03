import pytest
from app.main import app, url_store

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        url_store.clear()  # Reset before each test
        yield client

def test_health_check(client):
    response = client.get('/')
    assert response.status_code == 200
    data = response.get_json()
    assert data['status'] == 'healthy'
    assert data['service'] == 'URL Shortener API'

def test_shorten_url(client):
    response = client.post('/api/shorten', json={'url': 'https://example.com'})
    assert response.status_code == 201
    data = response.get_json()
    assert 'short_code' in data
    assert 'short_url' in data

def test_redirect(client):
    res = client.post('/api/shorten', json={'url': 'https://example.com'})
    code = res.get_json()['short_code']

    redirect_res = client.get(f'/{code}', follow_redirects=False)
    assert redirect_res.status_code == 302
    assert redirect_res.headers['Location'] == 'https://example.com'

def test_stats(client):
    res = client.post('/api/shorten', json={'url': 'https://example.com'})
    code = res.get_json()['short_code']

    client.get(f'/{code}')  # Trigger click

    stats = client.get(f'/api/stats/{code}')
    data = stats.get_json()
    assert stats.status_code == 200
    assert data['clicks'] == 1
    assert data['url'] == 'https://example.com'
    assert 'created_at' in data

def test_404_for_invalid_code(client):
    response = client.get('/api/stats/bad123')
    assert response.status_code == 404

def test_invalid_url(client):
    response = client.post('/api/shorten', json={'url': 'invalid'})
    assert response.status_code == 400
