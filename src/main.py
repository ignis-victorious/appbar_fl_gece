#
#  Import LIBRARIES
import flet as ft

#  Import FILES
# #


def main(page: ft.Page) -> None:
    page.window.width = 400
    page.window.height = 400
    page.title = "AppBar"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    def xx(e) -> None:
        print("Pressed - Item 1")

    def yy(e) -> None:
        print("Preseed - Item 2")

    appbar = ft.AppBar(
        bgcolor="#1F7EE2",
        leading=ft.Icon(name=ft.Icons.PALETTE),  # sol taraf
        title=ft.Text(value="AppBar Example"),
        center_title=True,
        # color="#1FE266",
        actions=[
            ft.IconButton(icon=ft.Icons.WB_SUNNY_OUTLINED),
            ft.IconButton(icon=ft.Icons.FILTER_3),
            #
            ft.PopupMenuButton(
                items=[
                    ft.PopupMenuItem(text="Item 1", on_click=yy),
                    ft.PopupMenuItem(),  # divider
                    ft.PopupMenuItem(text="Item 2", on_click=xx),
                ]
            ),
        ],
    )

    page.add(appbar)

    page.update()


if __name__ == "__main__":
    ft.app(target=main)
