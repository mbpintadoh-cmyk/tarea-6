class Autor: 
    def __init__(self, nombre, bio, especialidad, redes_sociales):
        self.nombre = nombre
        self.bio = bio
        self.especialidad = especialidad
        self.redes_sociales = redes_sociales

    def to_dict(self):
        return {
            "nombre": self.nombre,
            "bio": self.bio,
            "especialidad": self.especialidad,
            "redes_sociales": self.redes_sociales
        }

class Post:
    def __init__(self, id, titulo, contenido, autor, tags, estado):
        self.id = id
        self.titulo = titulo
        self.contenido = contenido
        self.autor = autor
        self.tags = tags
        self.estado = estado

    def to_dict(self):
        return {
            "id": self.id,
            "titulo": self.titulo,
            "contenido": self.contenido,
            "autor": self.autor.to_dict(),
            "tags": self.tags,
            "estado": self.estado
        }

class Blog:
    def __init__ (self, posts):
        self.posts = posts

    def listar_posts(self):
        print("Posts disponibles:")
        return self.posts

    def buscar_posts_por_titulo(self, termino):
        resultados = []
        for post in self.posts:
            try:
                if termino.lower() in post.titulo.lower():
                    resultados.append(post)
            except (AttributeError, TypeError):
                continue

        return resultados

    def filtrar_posts_por_tag(self, tag):
        resultados = []
        for post in self.posts:
            try:
                for busqueda in post.tags:
                    if tag.lower() == busqueda.strip().lower():
                     resultados.append(post)
            except (AttributeError, TypeError):
                continue
        return resultados

    def agregar_posts(self, post):
        self.posts.append(post)

    def validar_post(self, post):
        if not isinstance(post, Post):
            return "El post no es un Post"

        if not isinstance(post.autor, Autor):
            return "El autor no es valido"

        if not isinstance(post.id, int):
            return "El ID no es válido"

        if not isinstance(post.tags, list):
            return "Los tags no son una lista"

        try:
            if not post.titulo.strip():
                return "El título está vacío"

            if not post.contenido.strip():
                return "El contenido está vacío"

            if not post.autor.nombre.strip():
                return "El nombre del autor está vacío"

            if not post.tags:
                return "Faltan etiquetas"

            for tag in post.tags:
                if not tag.strip():
                    return "Hay una etiqueta vacía"

        except (TypeError, AttributeError):
            return "Datos incorrectos"

        if post.estado not in ("borrador", "publicado", "archivado"):
            return "Estado no permitido"

        return "válido"

    def obtener_posts(self):
        return self.posts
