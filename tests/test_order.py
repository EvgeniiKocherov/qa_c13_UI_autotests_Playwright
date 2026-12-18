import os
from playwright.sync_api import expect
from dotenv import load_dotenv
import pytest

load_dotenv()

BASE_URL = os.getenv("BASE_URL")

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
