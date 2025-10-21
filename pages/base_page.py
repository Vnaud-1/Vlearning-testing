class BasePage:
    def __init__(self, page):
        self.page = page

    def goto(self, url):
        self.page.goto(url, wait_until="domcontentloaded")

    def get_text(self, selector):
        return self.page.inner_text(selector)
