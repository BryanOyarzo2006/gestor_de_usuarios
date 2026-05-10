import flet as ft
from .base_view import BaseView

class EditUser(BaseView):
    def __init__(self, app):
        self.app = app

    def build_header(self):

        # Encabezado
        return ft.Container(
            ft.Column([
                ft.Text(
                    "Editar un usuario",
                    size=32
                )
            ])
        )
    
    def build_content(self):

        return ft.Container(
            ft.Column([
                # Textos
                ft.Text("Ingresa el nombre del usuario que deseas modificar"),

                # Campos de Texto
                ft.TextField(label="Nombre"),

                # Botones 
                ft.FilledButton("Buscar usuario"),
                ft.ElevatedButton(
                    "Cancelar",
                    on_click=lambda e: self.app.navigate_to("home")                  
                    )
                ]
            )
        )
    
