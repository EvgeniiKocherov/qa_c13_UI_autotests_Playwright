import os
from datetime import datetime
from pathlib import Path
import pytest
from playwright.sync_api import Page
from order_page import OrderPage



SCREENSHOTS_DIR = Path("screenshots")

@pytest.fixture
def page(browser, request):
    page = browser.new_page()

    yield page

    # TODO: если тест завершился с ошибкой, сохранить скриншот
    # Подсказка: используйте request.node.rep_call.failed
    # Скриншоты сохраняйте в папку screenshots/
    if request.node.rep_call.failed:
        page.screenshot(path=f"screenshots/{request.node.name}.png")

    page.close()


@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)


@pytest.fixture
def order_page(page):
    return OrderPage(page)

@pytest.fixture
def order_data():
    return {
        "name": "Иван",
        "phone": "+79990000000",
        "surname": "Иванов",
        "address": "Москва, ул. Поляны, д. 15",
        "metro_search": "Бульвар",
        "metro_option": "Бульвар Дмитрия Донского",
        "date": "15.12.2026",
        "rent_period": "двое суток",
        "color": "серая безысходность",
    }
