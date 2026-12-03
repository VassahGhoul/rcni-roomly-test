import pytest
from playwright.sync_api import Page, expect


def test_successful_booking(page: Page, base_url: str):
    """Позитивный тест: успешное бронирование с валидными данными."""
    page.goto(base_url)
    
    # Заполнение формы валидными данными
    page.select_option("#room", "medium")
    page.fill("#date", "2026-12-10")       # Будущая дата
    page.fill("#start-time", "10:00")
    page.fill("#end-time", "11:00")        # Длительность 1 час (в рамках 30м - 4ч)
    page.fill("#participants", "5")        # <= 10 для комнаты medium
    page.fill("#name", "Иван Тестовый")
    page.fill("#email", "ivan.test@company.ru")
    
    # Отправка
    page.click("button[type='submit']")
    
    # Проверка успешного сообщения
    status = page.locator("#form-status")
    expect(status).to_contain_text("Бронирование создано")
    expect(status).to_contain_text("Иван Тестовый")


def test_invalid_booking_past_date(page: Page, base_url: str):
    """Негативный тест: попытка бронирования на прошедшую дату."""
    page.goto(base_url)
    
    page.select_option("#room", "small")
    page.fill("#date", "2020-01-01")       # Прошедшая дата
    page.fill("#start-time", "10:00")
    page.fill("#end-time", "11:00")
    page.fill("#participants", "2")
    page.fill("#name", "Иван Тестовый")
    page.fill("#email", "ivan.test@company.ru")
    
    page.click("button[type='submit']")
    
    # Проверка появления ошибок
    status = page.locator("#form-status")
    expect(status).to_contain_text("Проверьте, пожалуйста, заполнение формы")
    expect(page.locator("[data-error-for='date']")).to_contain_text("Дата не может быть в прошлом")


@pytest.mark.xfail(
    strict=True, 
    reason="BUG-01: Отсутствует проверка минимальной длительности бронирования (30 минут)", 
    raises=AssertionError
)
def test_discovered_defect_short_duration(page: Page, base_url: str):
    """Проверка BUG-01: бронирование на 1 минуту (меньше 30 минут).
    strict=True гарантирует, что если баг исправят, тест упадет, 
    сигнализируя об изменении поведения приложения.
    """
    page.goto(base_url)
    
    page.select_option("#room", "small")
    page.fill("#date", "2026-12-10")
    page.fill("#start-time", "10:00")
    page.fill("#end-time", "10:01")        # Длительность 1 минута (баг)
    page.fill("#participants", "2")
    page.fill("#name", "Иван Тестовый")
    page.fill("#email", "ivan.test@company.ru")
    
    page.click("button[type='submit']")
    
    # Ожидаем ошибку (которой не будет из-за бага, поэтому тест упадет и станет XFAIL)
    status = page.locator("#form-status")
    expect(status).to_contain_text("Проверьте, пожалуйста")