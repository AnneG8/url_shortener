from fastapi.testclient import TestClient

from app.config import settings


def test_create_short_url(client: TestClient) -> None:
    response = client.post(
        '/shorten',
        json={'url': 'https://example.com/'},
    )

    assert response.status_code == 200

    data = response.json()
    assert 'short_url' in data
    assert data['short_url'].startswith(f'{settings.BASE_URL}/')


def test_redirect_to_original_url(client: TestClient) -> None:
    test_url = 'https://example.com/'
    create = client.post(
        '/shorten',
        json={'url': test_url},
    )
    short_url = create.json()['short_url']
    code = short_url.rsplit('/', 1)[-1]

    response = client.get(f'/{code}', follow_redirects=False)

    assert response.status_code == 307
    assert response.headers['location'] == test_url


def test_redirect_not_found(client: TestClient) -> None:
    response = client.get('/unknown-code')

    assert response.status_code == 404


def test_invalid_url(client: TestClient) -> None:
    response = client.post(
        '/shorten',
        json={'url': 'not-a-url'},
    )

    assert response.status_code == 422
