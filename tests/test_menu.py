from traycore.menu import MenuBuilder


def test_menu_builder():

    called = False

    def callback():
        nonlocal called
        called = True

    menu = MenuBuilder().add("Refresh", callback).add("Exit", callback)

    assert len(menu.items) == 2

    menu.items[0].callback()

    assert called
