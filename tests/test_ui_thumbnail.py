from pages.home_page import HomePage

def test_thumbnail_display(page):
    homepage = HomePage(page)
    homepage.goto("https://demo2.cybersoft.edu.vn/khoahoc/")

    thumbnails = homepage.all_thumbnails()
    print(f"Tìm thấy {len(thumbnails)} ảnh trên trang.")

    assert len(thumbnails) > 0, "Không có hình thumbnail nào hiển thị."

    for img in thumbnails[:5]:
        src = page.evaluate("(img) => img.src", img)
        print(f"Ảnh: {src}")
        natural_width = page.evaluate("(img) => img.naturalWidth", img)
        natural_height = page.evaluate("(img) => img.naturalHeight", img)
        assert natural_width > 50 and natural_height > 50, f"Ảnh {src} bị vỡ hoặc chưa load đúng."
