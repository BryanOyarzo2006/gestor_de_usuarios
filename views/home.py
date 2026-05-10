import flet as ft
from .base_view import BaseView

class Home(BaseView):
    def __init__(self, app):
        self.app = app

    def build_header(self):

        # Retorna el contenido del encabezado
        return ft.Container(
            ft.Column([
                ft.Text(
                    "Administración de Usuarios",
                    size=32
                    ),
                ft.Text(
                    "Seleccione el servicio"
                )
            ])
        )

    def build_content(self):

        # Retorna el contenido del cuerpo
        return ft.Column([
            ft.FilledButton(
                "Crear un usuario",
                on_click=lambda e: self.app.navigate_to("create_user")
                ),

            ft.FilledButton(
                "Editar un usuario",
                on_click=lambda e: self.app.navigate_to("edit_user")
                )
        ])

