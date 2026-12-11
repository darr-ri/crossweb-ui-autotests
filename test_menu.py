import re
from playwright.sync_api import Page, expect
import pytest

# ТЕСТ-КЕЙС TC-001: Проверка отображения логотипа в основном меню
def test_tc_001_logo_visible(logged_in_page: Page):
    # Проверяем, что первый графический элемент (логотип Cross Web) отображается в меню
    logo = logged_in_page.locator("svg, img").first
    expect(logo).to_be_visible()


# ТЕСТ-КЕЙС TC-002: Переход к созданию нового отчета
def test_tc_002_create_report(logged_in_page: Page):
    # Вход в систему уже выполнен автоматически!
    create_btn = logged_in_page.get_by_text("Создать отчёт")
    expect(create_btn).to_be_visible()
    create_btn.click()

    # Ожидаемый результат: происходит переход на страницу создания отчета
    expect(logged_in_page).to_have_url(re.compile("configure|create|report"))


# ТЕСТ-КЕЙС TC-008: Поиск несуществующего шаблона
def test_tc_008_search_nonexistent_template(logged_in_page: Page):
    # Переходим в раздел "Шаблоны"
    logged_in_page.get_by_text("Шаблоны").click()

    # Кликаем в поле "Начните искать" и вводим "Hello"
    search_input = logged_in_page.get_by_role("textbox", name="Начните искать")
    search_input.click()
    search_input.fill("Hello")
    search_input.press("Enter")

    # Ожидаемый результат: отображается "ничего не найдено"
    expect(logged_in_page.get_by_text("ничего не найдено", exact=False)).to_be_visible()


# ТЕСТ-КЕЙС TC-033: Выход из системы
def test_tc_033_logout(logged_in_page: Page):
    # Шаг 1: Нажимаем на кнопку "Выйти" в основном меню
    logged_in_page.get_by_text("Выйти").click()

    # Ожидаемый результат: сессия завершена, отображается страница входа (поле логина)
    expect(logged_in_page.locator('input[name="username"]')).to_be_visible()


# ТЕСТ-КЕЙС TC-034: Попытка вернуться в меню кнопкой «Назад» после выхода
@pytest.mark.xfail(reason="Баг: после выхода кнопка 'Назад' возвращает на страницу меню")
def test_tc_034_back_after_logout(logged_in_page: Page):
    # Предусловие: пользователь только что нажал "Выйти"
    logged_in_page.get_by_text("Выйти").click()
    expect(logged_in_page.locator('input[name="username"]')).to_be_visible()

    # Шаг 1: Нажимаем кнопку "Назад" в браузере
    logged_in_page.go_back()

    # Ожидаемый результат: доступ к меню запрещен, пользователь остается на странице авторизации
    expect(logged_in_page.locator('input[name="username"]')).to_be_visible()
