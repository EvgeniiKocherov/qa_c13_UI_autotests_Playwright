from playwright.sync_api import Page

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