class Usuario:
    def __init__(self, usuario_id, usuario_nombre, usuario_email, role_id, role_nombre="Administrador"):
        self.usuario_id = usuario_id
        self.usuario_nombre = usuario_nombre
        self.usuario_email = usuario_email
        self.role_id = role_id
        self.role_nombre = role_nombre