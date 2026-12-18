import os
from playwright.sync_api import expect
from dotenv import load_dotenv
import pytest

load_dotenv()

BASE_URL = os.getenv("BASE_URL")

class OrderPage:
    def __init__(self, page):
        self.page = page
        self.name = page.get_by_role("textbox", name="* Имя")
        self.phone = page.get_by_placeholder("Телефон")
        self.surname = page.get_by_role("textbox", name="* Фамилия")
        self.address = page.get_by_placeholder("Адрес")
        self.metro = page.get_by_role("textbox", name="* Станция метро")
        self.next_btn = page.get_by_role("button", name="Далее")

    def open(self, BASE_URL):
        self.page.goto(f"{BASE_URL}/order")

    def fill_contacts(self, name, phone, surname, address):
        self.name.fill(name)
        self.phone.fill(phone)
        self.surname.fill(surname)
        self.address.fill(address)

    def select_metro(self, search, option_text):
        self.metro.click()
        self.metro.fill(search)
        self.page.locator(".select-search__option", has_text=option_text).click()

    def click_next(self):
        self.next_btn.click()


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

def test_successful_order(page, order_page, order_data):
    
    #TODO:
    #1. Открыть форму заказа
    order_page.open(BASE_URL)
    #2. Заполнить все поля корректно
    order_page.fill_contacts(order_data["name"], order_data["phone"], order_data["surname"], order_data["address"])
    order_page.select_metro(order_data["metro_search"], order_data["metro_option"])
    order_page.click_next()
    date_input = page.get_by_role("textbox", name="* Когда привезти самокат")
    date_input.fill(order_data["date"])
    date_input.press("Enter")
    page.locator(".Dropdown-control").click()
    page.locator(".Dropdown-option", has_text = order_data["rent_period"]).click()
    page.get_by_role("checkbox", name = order_data["color"]).click()
    #3. Отправить заказ
    page.get_by_role("button", name="Заказать").nth(1).click()
    page.get_by_role("button", name="Да", exact = True).click()
    #4. Проверить сообщение об успехе
    expect(page.get_by_text("Заказ оформлен")).to_be_visible()
   

def test_empty_required_field(page, order_page, order_data):
    #'''
    #TODO:
    #1. Открыть форму заказа
    order_page.open(BASE_URL)
    #2. Оставить обязательное поле пустым
    order_page.fill_contacts(order_data["name"], order_data["phone"], order_data["surname"], order_data["address"])
    #3. Отправить форму
    order_page.click_next()
    #4. Проверить ошибку валидации
    expect(page.get_by_text("Выберите станцию")).to_be_visible()
    


def test_invalid_phone_format(page, order_page, order_data):
    #'''
    #TODO:
    #1. Открыть форму заказа
    order_page.open(BASE_URL)
    #2. Ввести телефон в неверном формате
    order_page.fill_contacts(order_data["name"], "8-926-637-78-56", order_data["surname"], order_data["address"])
    order_page.select_metro(order_data["metro_search"], order_data["metro_option"])
    #3. Отправить форму
    order_page.click_next()
    #4. Проверить ошибку валидации
    expect(page.get_by_text("Введите корректный номер")).to_be_visible()
