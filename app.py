import flet as ft
from views.home import Home
from views.create_user import CreateUser
from views.edit_user import EditUser

class App:
    def __init__(self, page: ft.Page):
        self.page = page # Page es el ft.Page (ventana principal)
        self.current_view = None

        # Configuración principal de la ventana
        self.page.title = "Sistema de Usuarios"
        self.page.theme_mode = ft.ThemeMode.LIGHT
        self.page.window_height = 600
        self.page.window_width = 800
        self.page.padding = 20

        # Instanciamos todas las vistas
        self.views = {
            "home": Home(self),
            "create_user": CreateUser(self),
            "edit_user": EditUser(self),
        }

        # Navega a la vista inicial
        self.navigate_to("home")

    # Este método permite poder navegar entre las distintas vistas
    def navigate_to(self, view_name: str):
        # Cambia a una vista específica

        if view_name in self.views:
            self.page.clean()
            self.current_view = self.views[view_name]
            self.page.add(self.current_view.build())
            self.page.update()

    def build(self):

        # Esta variable contendrá el layout que retorna "build" de "Class Home".
        interface = self.home.build()
        
        return self.page.add(interface) 

def main(page: ft.Page):
    App(page)

ft.app(target=main)
