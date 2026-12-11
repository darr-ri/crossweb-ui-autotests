from playwright.sync_api import Page, expect

# ТЕСТ-КЕЙС TC-027: Переключение разделителя (точка и запятая) во вкладке "Настройки"
def test_settings_separator_switch(logged_in_page: Page):
    logged_in_page.get_by_text("Настройки").click()
    
    # Находим текст "Разделитель"
    separator_label = logged_in_page.get_by_text("Разделитель")
    expect(separator_label).to_be_visible()

    # Находим общий контейнер строки "Разделитель" и кликаем по кнопкам переключения внутри него
    row = separator_label.locator("..")
    row.locator("div").last.click()

    # Возвращаем настройки по умолчанию
    logged_in_page.get_by_role("button", name="по умолчанию").click()


# ТЕСТ-КЕЙС TC-030: Поиск существующего параметра (ADF) во вкладке "Округление статистик"
def test_settings_search_existing_param(logged_in_page: Page):
    logged_in_page.get_by_text("Настройки").click()
    logged_in_page.get_by_text("Округление статистик").click()

    search_input = logged_in_page.get_by_role("textbox", name="Поиск")
    search_input.fill("ADF")

    # Проверяем, что в поле поиска введено ADF и параметр появился в списке (ждем до 10 сек)
    expect(search_input).to_have_value("ADF")
    expect(logged_in_page.get_by_text("ADF", exact=True).first).to_be_visible(timeout=10000)


# ТЕСТ-КЕЙС TC-031: Поиск несуществующего параметра (-500)
def test_settings_search_nonexistent_param(logged_in_page: Page):
    logged_in_page.get_by_text("Настройки").click()
    logged_in_page.get_by_text("Округление статистик").click()

    search_input = logged_in_page.get_by_role("textbox", name="Поиск")
    search_input.fill("-500")

    # Проверяем, что в поле поиска введено -500 и строки параметров пропали (кнопок "+" больше нет)
    expect(search_input).to_have_value("-500")
    expect(logged_in_page.get_by_text("+", exact=True)).to_have_count(0)


# ТЕСТ-КЕЙС: TC-028 Изменение округления статистик кнопками "+" и "-"
def test_settings_rounding_buttons(logged_in_page: Page):
    logged_in_page.get_by_text("Настройки").click()
    logged_in_page.get_by_text("Округление статистик").click()

    logged_in_page.get_by_role("button").nth(4).click()
    logged_in_page.get_by_role("button").nth(3).click()
    logged_in_page.get_by_role("button", name="по умолчанию").click()


# ТЕСТ-КЕЙС TC-029: Проверка граничных значений счетчика округления (не уходит в минус)
def test_tc_029_rounding_boundary_zero(logged_in_page: Page):
    logged_in_page.get_by_text("Настройки").click()
    logged_in_page.get_by_text("Округление статистик").click()

    # Несколько раз нажимаем кнопку "-" (nth(3)), чтобы довести счетчик до нуля
    minus_btn = logged_in_page.get_by_role("button").nth(3)
    for _ in range(6):
     if minus_btn.is_enabled():
      minus_btn.click()

    # Ожидаемый результат: кнопка "-" заблокирована, значение не уходит в минус
    expect(minus_btn).to_be_disabled()
    logged_in_page.get_by_role("button", name="по умолчанию").click()
