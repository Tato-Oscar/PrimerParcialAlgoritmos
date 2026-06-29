class Nodo:
    def __init__(self, info=None):
        self.info = info
        self.sig = None

class Pila:
    def __init__(self):
        self.cima = None
        self.tamano = 0

    def push(self, info):
        nuevo_nodo = Nodo(info)
        nuevo_nodo.sig = self.cima
        self.cima = nuevo_nodo
        self.tamano += 1

    def pop(self):
        if not self.is_empty():
            info = self.cima.info
            self.cima = self.cima.sig
            self.tamano -= 1
            return info
        return None

    def is_empty(self):
        return self.cima is None

class Cola:
    def __init__(self):
        self.frente = None
        self.final = None
        self.tamano = 0

    def arrive(self, info):
        nuevo_nodo = Nodo(info)
        if self.is_empty():
            self.frente = nuevo_nodo
        else:
            self.final.sig = nuevo_nodo
        self.final = nuevo_nodo
        self.tamano += 1

    def atencion(self):
        if not self.is_empty():
            info = self.frente.info
            self.frente = self.frente.sig
            if self.frente is None:
                self.final = None
            self.tamano -= 1
            return info
        return None

    def is_empty(self):
        return self.frente is None

class ListaEnlazada:
    def __init__(self):
        self.inicio = None
        self.tamano = 0

    def insertar_ordenado(self, info, criterio):
        nuevo_nodo = Nodo(info)
        if self.inicio is None or info[criterio] < self.inicio.info[criterio]:
            nuevo_nodo.sig = self.inicio
            self.inicio = nuevo_nodo
        else:
            anterior = self.inicio
            actual = self.inicio.sig
            while actual is not None and actual.info[criterio] <= info[criterio]:
                anterior = actual
                actual = actual.sig
            nuevo_nodo.sig = actual
            anterior.sig = nuevo_nodo
        self.tamano += 1

    def recorrer(self):
        actual = self.inicio
        while actual is not None:
            yield actual.info
            actual = actual.sig