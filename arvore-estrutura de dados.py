class Node:
    def __init__(self, content):
        self.left = None
        self.right = None
        self.content = content


class Tree:
    def __init__(self):
        self.root = None

# inserção
    def add(self, content, root=None):
        if self.root is None:
            self.root = Node(content)
            return

        if root is None:
            root = self.root

        if content.lower() == root.content.lower():
            return  # evita duplicados

        if content.lower() < root.content.lower():
            if root.left is None:
                root.left = Node(content)
            else:
                self.add(content, root.left)
        else:
            if root.right is None:
                root.right = Node(content)
            else:
                self.add(content, root.right)

# busca
    def search(self, content, root=None):
        if self.root is None:
            return False

        if root is None:
            root = self.root

        if root.content.lower() == content.lower():
            return True

        if content.lower() < root.content.lower():
            if root.left is None:
                return False
            return self.search(content, root.left)
        else:
            if root.right is None:
                return False
            return self.search(content, root.right)

# remoção — 3 casos clássicos da BST
    def remove(self, content, root=None):
        if self.root is None:
            return None

        if root is None:
            root = self.root

        if content.lower() < root.content.lower():
            if root.left:
                root.left = self.remove(content, root.left)

        elif content.lower() > root.content.lower():
            if root.right:
                root.right = self.remove(content, root.right)

        else:
            # CASO 1 — nó folha
            if root.left is None and root.right is None:
                return None
            # CASO 2 — um filho
            if root.left is None:
                return root.right
            if root.right is None:
                return root.left
            # CASO 3 — dois filhos: substitui pelo sucessor (mínimo da direita)
            successor = root.right
            while successor.left:
                successor = successor.left
            root.content = successor.content
            root.right = self.remove(successor.content, root.right)

        return root

# percurso em ordem 
    def in_order(self, root=None):
        if self.root is None:
            return
        if root is None:
            root = self.root
        if root.left:
            self.in_order(root.left)
        print(root.content)
        if root.right:
            self.in_order(root.right)

# percurso
    def pre_order(self, root=None):
        if self.root is None:
            return
        if root is None:
            root = self.root
        print(root.content)
        if root.left:
            self.pre_order(root.left)
        if root.right:
            self.pre_order(root.right)

# percurso pós-ordem 
    def post_order(self, root=None):
        if self.root is None:
            return
        if root is None:
            root = self.root
        if root.left:
            self.post_order(root.left)
        if root.right:
            self.post_order(root.right)
        print(root.content)

# contagem de nós — O(n)
    def count(self, root=None, _init=True):
        if _init:
            root = self.root
        if root is None:
            return 0
        return 1 + self.count(root.left, False) + self.count(root.right, False)

# altura da árvore 
    def height(self, root=None, _init=True):
        if _init:
            root = self.root
        if root is None:
            return -1
        return 1 + max(self.height(root.left, False), self.height(root.right, False))

# visualização da árvore no terminal
    def show(self, node=None, prefix="", is_left=True):
        if self.root is None:
            print("árvore vazia!")
            return
        if node is None:
            node = self.root
            print(node.content)

        children = []
        if node.left:
            children.append((node.left, True))
        if node.right:
            children.append((node.right, False))

        for i, (child, left) in enumerate(children):
            is_last = i == len(children) - 1
            connector = "└── " if is_last else "├── "
            print(prefix + connector + child.content)
            extension = "    " if is_last else "│   "
            self.show(child, prefix + extension, left)


# sistema
tree = Tree()
book_data = {}


def cadastrar():
    isbn   = input("ISBN do livro : ")
    titulo = input("título        : ")
    autor  = input("autor         : ")

    if tree.search(isbn):
        print("livro já cadastrado!")
        return

    tree.add(isbn)
    book_data[isbn] = {"titulo": titulo, "autor": autor}
    print("livro cadastrado com sucesso!")


def buscar():
    isbn = input("ISBN do livro : ")
    if tree.search(isbn):
        dados = book_data[isbn]
        print(f"livro encontrado!")
        print(f"  título : {dados['titulo']}")
        print(f"  autor  : {dados['autor']}")
    else:
        print("livro não encontrado!")


def remover():
    isbn = input("ISBN do livro : ")
    if tree.search(isbn):
        tree.root = tree.remove(isbn)
        book_data.pop(isbn, None)
        print("livro removido com sucesso!")
    else:
        print("livro não encontrado!")


def listar():
    print("\n⋆⋆⋆ lista de livros (InOrder — ordem alfabética de ISBN) ⋆⋆⋆")
    tree.in_order()


def estatisticas():
    print("\n⋆⋆⋆ estatísticas da árvore ⋆⋆⋆")
    print(f"  total de livros  : {tree.count()}")
    print(f"  altura da árvore : {tree.height()}")
    print("\n  pré-ordem  (Raiz → Esq → Dir):")
    tree.pre_order()
    print("\n  pós-ordem  (Esq → Dir → Raiz):")
    tree.post_order()


# dados iniciais para demonstração
_demo = [
    ("978-85-508-0341-8", "Estruturas de Dados",   "Cormen"),
    ("978-85-352-8926-0", "Redes de Computadores", "Tanenbaum"),
    ("978-85-764-8691-2", "Clean Code",            "Martin"),
    ("978-85-430-0855-7", "Sistemas Operacionais", "Silberschatz"),
    ("978-85-540-0092-0", "Python Fluente",        "Ramalho"),
]
for _isbn, _titulo, _autor in _demo:
    tree.add(_isbn)
    book_data[_isbn] = {"titulo": _titulo, "autor": _autor}


# menu
while True:
    print("\n⋆⋆⋆⋆⋆⋆⋆⋆⋆⋆⋆⋆⋆⋆⋆⋆⋆⋆⋆⋆⋆⋆⋆⋆⋆⋆⋆⋆⋆⋆⋆⋆⋆⋆⋆")
    print("sistema de gerenciamento de biblioteca:")
    print("⋆⋆⋆⋆⋆⋆⋆⋆⋆⋆⋆⋆⋆⋆⋆⋆⋆⋆⋆⋆⋆⋆⋆⋆⋆⋆⋆⋆⋆⋆⋆⋆⋆⋆⋆")
    print("\n⋆1) cadastrar livro")
    print("⋆2) buscar livro")
    print("⋆3) remover livro")
    print("⋆4) listar livros (InOrder)")
    print("⋆5) estatísticas e percursos")
    print("⋆6) visualizar árvore")
    print("⋆7) sair")

    option = input("\nescolha uma opção: ")

    if option == "1":
        cadastrar()
    elif option == "2":
        buscar()
    elif option == "3":
        remover()
    elif option == "4":
        listar()
    elif option == "5":
        estatisticas()
    elif option == "6":
        print("\n⋆⋆⋆ árvore de livros ⋆⋆⋆")
        tree.show()
    elif option == "7":
        print("saindo...")
        break
    else:
        print("opção inválida.")