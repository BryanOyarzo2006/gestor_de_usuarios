class Usuario:
    def __init__(self, name, rut, email, phone):
        self.name = name
        self._rut = rut
        self._email = email
        self.phone = phone

    # Métodos getter
    def get_rut(self):
        return self._rut
    
    def get_email(self):
        return self._email