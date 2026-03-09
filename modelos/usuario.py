class Usuario:
    """
    Representa a un usuario de la biblioteca.
    """

    def __init__(self, nombre, id_usuario):
        self.nombre = nombre
        self.id_usuario = id_usuario

        # Lista para almacenar libros prestados
        self.libros_prestados = []

    def prestar_libro(self, libro):
        self.libros_prestados.append(libro)

    def devolver_libro(self, isbn):
        for libro in self.libros_prestados:
            if libro.isbn == isbn:
                self.libros_prestados.remove(libro)
                return libro
        return None

    def listar_libros(self):
        return self.libros_prestados

    def __str__(self):
        return f"Usuario: {self.nombre} | ID: {self.id_usuario}"