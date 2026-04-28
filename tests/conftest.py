import pytest
from pages.tasks_page import TasksPage


# Ise this code in the conftest.py
# In case you want to open browser before each class
@pytest.fixture(scope="class", autouse=True)
def setup_page_class(request, browser):
    request.cls.page = browser.new_page()
    request.cls.page.goto("https://mytinytodo.net/demo/#list/1")
    request.cls.tasks_page = TasksPage(request.cls.page)

    yield
    request.cls.page.close()
    browser.close()