import pytest
from selenium import webdriver


def pytest_addoption(parser):
    parser.addoption('--language', action='store', default='en-gb', help='Browser interface language')


@pytest.fixture
def browser(request):
    language = request.config.getoption('language')
    options = webdriver.ChromeOptions()
    options.add_experimental_option('prefs', {'intl.accept_languages': language})
    options.add_argument('--headless=new')
    with webdriver.Chrome(options=options) as instance:
        yield instance
