from pages.login import login
import pytest

@pytest.mark.parametrize("username,password",[
    ("standard_user","secret_sauce")
])

def test_login(driver, username, password):

    obj = login(driver)

    obj.open_url("https://www.saucedemo.com/")
    obj.enter_username(username)
    obj.enter_password(password)
    obj.click_login()

    assert "inventory" in driver.current_url, "Login Failed"