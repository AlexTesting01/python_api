import pytest
import requests
import configparser

@pytest.fixture(scope="session")
def api_config():
    """Reads configuration from the .ini file."""
    config = configparser.ConfigParser()
    config.read('config/dev_config.ini')
    return config['api']

@pytest.fixture(scope="session")
def base_url(api_config):
    """Provides the base URL for the tests."""
    return api_config['base_url']

@pytest.fixture(scope="session")
def api_session():
    """Creates and provides a requests session for all tests."""
    with requests.Session() as session:
        yield session