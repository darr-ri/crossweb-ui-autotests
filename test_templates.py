import re
import pytest
from playwright.sync_api import Page, expect

# ТЕСТ-КЕЙС TC-003: Выбор отдельного шаблона ("18 - 1")
def test_tc_003_select_single_template(logged_in_page: Page):
    logged_in_page.get_by_text("Шаблоны").click()

    # Кликаем по отдельному шаблону (в интерфейсе отображается как "18 - 1")
    logged_in_page.get_by_text("- 1").first.click()

    # Ожидаемый результат: происходит переход на страницу отчёта/шаблона
    expect(logged_in_page).to_have_url(re.compile("report|configure|view"))

# ТЕСТ-КЕЙС TC-004: Отображение папок с шаблонами
def test_tc_004_display_template_folders(logged_in_page: Page):
    logged_in_page.get_by_text("Шаблоны").click()

    # Ожидаемый результат: на экране отображаются папки (например, Samples и Constlab)
    expect(logged_in_page.get_by_text("Samples")).to_be_visible()
    expect(logged_in_page.get_by_text("Constlab")).to_be_visible()

# ТЕСТ-КЕЙС TC-005: Открытие шаблона ("Gly") внутри папки ("Samples")
def test_tc_005_open_template_inside_folder(logged_in_page: Page):
    logged_in_page.get_by_text("Шаблоны").click()

    # Заходим в папку Samples и выбираем шаблон Gly
    logged_in_page.get_by_text("Samples").click()
    logged_in_page.get_by_text("Gly").click()

    # Ожидаемый результат: происходит переход на выбранный шаблон
    expect(logged_in_page).to_have_url(re.compile("report|configure|view"))

# ТЕСТ-КЕЙС TC-006: Открытие пустой папки с шаблонами ("Constlab")
@pytest.mark.xfail(reason="Известный баг из таблицы (TC-006): в пустой папке не выводится сообщение об отсутствии элементов")
def test_tc_006_open_empty_template_folder(logged_in_page: Page):
    logged_in_page.get_by_text("Шаблоны").click()

    # Открываем пустую папку Constlab
    logged_in_page.get_by_text("Constlab").click()

    # Ожидаемый результат по кейсу: отображается сообщение об отсутствии элементов
    expect(logged_in_page.get_by_text("пуст|нет элементов|ничего не найдено", exact=False)).to_be_visible()

# ТЕСТ-КЕЙС TC-007: Поиск существующего шаблона ("Test")
def test_tc_007_search_existing_template(logged_in_page: Page):
    logged_in_page.get_by_text("Шаблоны").click()

    # Вводим "Test" в строку поиска
    search_input = logged_in_page.get_by_role("textbox", name="Начните искать")
    search_input.fill("Test")

    # Ожидаемый результат: поисковик принял текст, а лишняя папка Constlab скрылась фильтром
    expect(search_input).to_have_value("Test")
    expect(logged_in_page.get_by_text("Constlab")).to_be_hidden()
