import flet as ft
from .base_view import BaseView

class CreateUser(BaseView):
    def __init__(self, app):
        self.app = app

    def build_header(self):

        # Retorna el contenido del encabezado
        return ft.Container(
            ft.Column([
                ft.Text(
                    "Agregar un usuario",
                    size=32
                )
            ])
        )
    
    def build_content(self):

        return ft.Container(
            ft.Column([

#===============# Entradas de Texto !!!
                ft.TextField(
                    label="Nombre"
                ),
                ft.TextField(
                    label="RUT",
                    input_filter=ft.NumbersOnlyInputFilter()
                ),
                ft.TextField(
                    label="Email"
                ),
                ft.TextField(
                    label="Phone"
                ),

#===============# Botones !!!
                ft.FilledButton("Aceptar"),
                ft.ElevatedButton(
                    "Cancelar",
                    on_click=lambda e: self.app.navigate_to("home")
                    )
                ]
            )
        )
    
