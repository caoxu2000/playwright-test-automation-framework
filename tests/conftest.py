import pytest
from pages.login import LoginPage


@pytest.fixture
def login_page(page):
    login = LoginPage(page)
    login.open()
    return login
