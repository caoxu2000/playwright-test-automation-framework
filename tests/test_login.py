import re
import pytest
from playwright.sync_api import expect


def test_successful_login(login_page):
    login_page.login('standard_user', 'secret_sauce')
    expect(login_page.page).to_have_url(re.compile(r'/inventory\.html$'))
    expect(login_page.page.locator('[data-test="title"]')).to_have_text('Products')


@pytest.mark.parametrize('username,password,message', [
    ('standard_user', 'wrong_password', 'Username and password do not match'),
    ('locked_out_user', 'secret_sauce', 'Sorry, this user has been locked out'),
], ids=['invalid-password', 'locked-out-user'])
def test_rejected_login(login_page, username, password, message):
    login_page.login(username, password)
    expect(login_page.error).to_contain_text(message)
    expect(login_page.submit).to_be_visible()
