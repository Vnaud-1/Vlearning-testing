import pytest
from datetime import datetime
from playwright.sync_api import sync_playwright

@pytest.fixture(scope="session")
def browser():
    """Khởi tạo trình duyệt Playwright"""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        yield browser
        browser.close()


@pytest.fixture(scope="function")
def page(browser, request):
    """Tạo trang mới cho mỗi test và chụp ảnh khi fail"""
    context = browser.new_context()
    page = context.new_page()
    yield page  # 👇 phần teardown bắt đầu sau yield

    try:
        # Nếu test bị fail → chụp ảnh lại
        if hasattr(request.node, "rep_call") and request.node.rep_call.failed:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            screenshot_path = f"reports/{request.node.name}_{timestamp}.png"
            page.screenshot(path=screenshot_path, full_page=True)
            print(f"\n📸 Screenshot saved: {screenshot_path}")
    except Exception as e:
        # Nếu Playwright lỗi (page đã đóng, không còn context, v.v.)
        print(f"\n⚠️ Không thể chụp ảnh do lỗi: {e}")
    finally:
        # Đảm bảo luôn đóng context
        context.close()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Hook của pytest để theo dõi pass/fail"""
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)
