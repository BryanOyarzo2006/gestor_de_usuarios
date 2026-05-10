import flet as ft

class BaseView:
    def __init__(self, app):
        self.app = app

    def build_header(self):
        raise NotImplementedError("Subclases deben implementar este método")
    
    def build_content(self):
        raise NotImplementedError("Subclases deben implementar este método")
    
    def build(self):
        # La estructura que tienen en común todas las vistas

        header = self.build_header()
        content = self.build_content()

        layout = ft.Container(
            expand=True,
            padding=20,
            content=ft.Column(
                controls=[header, content]
            )
        )

        return layout