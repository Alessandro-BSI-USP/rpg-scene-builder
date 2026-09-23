

class Tags:
    def __init__(self, nome):
        self.nome = nome.lower()

    def __str__(self):
        return f"#{self.nome}"