import re
import time
import pytest
from playwright.sync_api import Page, expect

# ТЕСТ-КЕЙС TC-009 – TC-012, TC-018: Отмена создания новой папки
def test_reports_cancel_create_folder(logged_in_page: Page):
    logged_in_page.get_by_text("Отчёты").click()
    logged_in_page.locator(".sc-qQKeD").first.click()
    logged_in_page.get_by_text("Создать папку").click()

    name_input = logged_in_page.get_by_role("textbox", name="Имя должно иметь минимум три буквы или цифры")
    name_input.fill("Отмененная папка")
    logged_in_page.get_by_role("button", name="Отменить").click()

    expect(name_input).to_be_hidden()
    expect(logged_in_page.get_by_text("Отмененная папка")).to_be_hidden()

# ТЕСТ-КЕЙС TC-014: Валидация минимальной длины названия папки (меньше 3 символов)
def test_reports_folder_name_validation(logged_in_page: Page):
    logged_in_page.get_by_text("Отчёты").click()
    logged_in_page.locator(".sc-qQKeD").first.click()
    logged_in_page.get_by_text("Создать папку").click()

    name_input = logged_in_page.get_by_role("textbox", name="Имя должно иметь минимум три буквы или цифры")
    name_input.fill("Аб")

    apply_btn = logged_in_page.get_by_role("button", name="Применить")
    expect(apply_btn).to_be_disabled()

# ТЕСТ-КЕЙС TC-013: Успешное создание и удаление новой папки
def test_reports_create_and_delete_folder(logged_in_page: Page):
    folder_name = f"Автотест {int(time.time())}"

    logged_in_page.get_by_text("Отчёты").click()
    logged_in_page.locator(".sc-qQKeD").first.click()
    logged_in_page.get_by_text("Создать папку").click()

    name_input = logged_in_page.get_by_role("textbox", name="Имя должно иметь минимум три буквы или цифры")
    name_input.fill(folder_name)
    logged_in_page.get_by_role("button", name="Применить").click()

    # Проверяем уведомление об успешном создании
    expect(logged_in_page.get_by_text(f"Папка {folder_name} успешно создана")).to_be_visible()

    # Обновляем страницу, чтобы список папок гарантированно перерисовался
    logged_in_page.reload()
    logged_in_page.get_by_text("Отчёты").click()

    created_folder = logged_in_page.get_by_text(folder_name, exact=True)
    created_folder.scroll_into_view_if_needed()
    expect(created_folder).to_be_visible()

    # Удаляем папку за собой
    folder_row = created_folder.locator("../..")
    folder_row.locator(".sc-qQKeD").click()
    logged_in_page.get_by_text("Удалить").click()
    logged_in_page.get_by_role("button", name="Применить").click()

    expect(created_folder).to_be_hidden()

# ТЕСТ-КЕЙС TC-015: Создание папки с дублирующимся именем
def test_tc_015_duplicate_folder_name(logged_in_page: Page):
    logged_in_page.get_by_text("Отчёты").click()
    logged_in_page.locator(".sc-qQKeD").first.click()
    logged_in_page.get_by_text("Создать папку").click()

    name_input = logged_in_page.get_by_role("textbox", name="Имя должно иметь минимум три буквы или цифры")
    name_input.fill("Отчеты 2026")
    logged_in_page.get_by_role("button", name="Применить").click()

    # Проверяем реальное системное сообщение об ошибке из интерфейса
    expect(logged_in_page.get_by_text("Не удалось создать папку, ошибка: Имя уже существует.")).to_be_visible()

# ТЕСТ-КЕЙС TC-016: Превышение максимальной длины названия папки (256+ символов)
def test_tc_016_folder_name_max_length(logged_in_page: Page):
    logged_in_page.get_by_text("Отчёты").click()
    logged_in_page.locator(".sc-qQKeD").first.click()
    logged_in_page.get_by_text("Создать папку").click()

    name_input = logged_in_page.get_by_role("textbox", name="Имя должно иметь минимум три буквы или цифры")
    name_input.fill("А" * 260)

    entered_value = name_input.input_value()
    apply_btn = logged_in_page.get_by_role("button", name="Применить")
    assert len(entered_value) < 260 or apply_btn.is_disabled()

# ТЕСТ-КЕЙС TC-017: Использование запрещенных символов ("Отчет * №")
@pytest.mark.xfail(reason="Известный баг из таблицы (TC-017): не отображается сообщение о недопустимых символах")
def test_tc_017_forbidden_symbols_in_folder_name(logged_in_page: Page):
    logged_in_page.get_by_text("Отчёты").click()
    logged_in_page.locator(".sc-qQKeD").first.click()
    logged_in_page.get_by_text("Создать папку").click()

    name_input = logged_in_page.get_by_role("textbox", name="Имя должно иметь минимум три буквы или цифры")
    name_input.fill("Отчет * №")
    logged_in_page.get_by_role("button", name="Применить").click()

    expect(logged_in_page.get_by_text("недопустим", exact=False)).to_be_visible()

# ТЕСТ-КЕЙС TC-019: Просмотр отчетов внутри папки
def test_tc_019_open_report_inside_folder(logged_in_page: Page):
    logged_in_page.get_by_text("Отчёты").click()
    logged_in_page.get_by_text("Отчеты 2026").click()
    logged_in_page.get_by_text("test", exact=True).click()

    expect(logged_in_page).to_have_url(re.compile("report|configure|view"))

# ТЕСТ-КЕЙС TC-020: Открытие пустой папки с отчетами ("Тест")
@pytest.mark.xfail(reason="Известный баг из таблицы (TC-020): в пустой папке не отображается сообщение об отсутствии элементов")
def test_tc_020_open_empty_report_folder(logged_in_page: Page):
    logged_in_page.get_by_text("Отчёты").click()
    logged_in_page.get_by_text("Тест", exact=True).click()

    expect(logged_in_page.get_by_text("пуст|нет элементов|ничего не найдено", exact=False)).to_be_visible()

# ТЕСТ-КЕЙС TC-021: Поиск по отчетам ("Test")
def test_tc_021_search_existing_report(logged_in_page: Page):
    logged_in_page.get_by_text("Отчёты").click()

    search_input = logged_in_page.get_by_role("textbox", name="Начните искать")
    search_input.fill("Test")

    expect(search_input).to_have_value("Test")
    expect(logged_in_page.get_by_text("test", exact=True).first).to_be_visible()

# ТЕСТ-КЕЙС TC-022: Поиск несуществующего отчета ("Земля")
def test_tc_022_search_nonexistent_report(logged_in_page: Page):
    logged_in_page.get_by_text("Отчёты").click()

    search_input = logged_in_page.get_by_role("textbox", name="Начните искать")
    search_input.fill("Земля")

    expect(logged_in_page.get_by_text("ничего не найдено", exact=False)).to_be_visible()

# ТЕСТ-КЕЙС TC-023: Проверка кнопки "Создать папку" в разделе отчетов
def test_tc_023_create_folder_button(logged_in_page: Page):
    logged_in_page.get_by_text("Отчёты").click()
    logged_in_page.locator(".sc-qQKeD").first.click()
    logged_in_page.get_by_text("Создать папку").click()

    expect(logged_in_page.get_by_role("textbox", name="Имя должно иметь минимум три буквы или цифры")).to_be_visible()
    logged_in_page.get_by_role("button", name="Отменить").click()

# ТЕСТ-КЕЙС TC-024: Проверка управления кнопки "Переместить" отчет
def test_tc_024_move_report_button(logged_in_page: Page):
    logged_in_page.get_by_text("Отчёты").click()
    report_row = logged_in_page.get_by_text("Отчет 1", exact=True).locator("../..")
    report_row.locator(".sc-qQKeD").click()

    move_btn = logged_in_page.get_by_text("Переместить")
    expect(move_btn).to_be_visible()
    move_btn.click()

# ТЕСТ-КЕЙС TC-025: Проверка управления кнопки "Переименовать" отчет
def test_tc_025_rename_report_button(logged_in_page: Page):
    logged_in_page.get_by_text("Отчёты").click()
    report_row = logged_in_page.get_by_text("Отчет 1", exact=True).locator("../..")
    report_row.locator(".sc-qQKeD").click()

    rename_btn = logged_in_page.get_by_text("Переименовать")
    expect(rename_btn).to_be_visible()
    rename_btn.click()

    cancel_btn = logged_in_page.get_by_role("button", name="Отменить")
    expect(cancel_btn).to_be_visible()
    cancel_btn.click()

# ТЕСТ-КЕЙС TC-026: Проверка управления кнопки "Удалить" отчет
def test_tc_026_delete_report_button(logged_in_page: Page):
    logged_in_page.get_by_text("Отчёты").click()
    report_row = logged_in_page.get_by_text("Отчет 1", exact=True).locator("../..")
    report_row.locator(".sc-qQKeD").click()

    expect(logged_in_page.get_by_text("Удалить")).to_be_visible()

