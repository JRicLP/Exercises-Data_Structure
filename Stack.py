#A Pilha é uma estrutura LIFO (Last in, First out) - O último a entrar é o primeiro a sair
#Iremos definir a estrutura básica de ligação da nossa Pilha, o Nó
class Node:
    def __init__(self, data):
        self.data = data #Dado que será embutido no Nó
        self.next = None
#Agora, iremos partir para a criação da estrutura da Pilha
class Stack:
    def __init__(self):
        self.top = None #Aqui, utilizamos um conceito de Top, o qual se refere ao topo da Pilha
        self._size = 0 #Tamanho da Pilha
    
    def push(self, element): #Esse é o método responsável por adicionar elementos ao topo da Pilha
        new_node = Node(element) #Aqui, criamos o novo nó que será inserido no topo da Pilha
        new_node.next = self.top #Aqui, fazemos com que o next do nó inserido seja a referência da antiga cabeça
        self.top = new_node #Aqui, fazemos com que a cabeça agora seja o nó inserido
        self._size += 1 #Aumentando o tamanho da Pilha
    
    def pop(self): #Esse método será responsável por remover o elemento que está no topo da Pilha e também retorná-lo
        #Em um primeiro caso, verificaremos se a Pilha não está vazia a partir do seu tamanho
        if self._size > 0:
            removed_node = self.top #Aqui, fazemos com que uma variável receba a referência do Nó que está no topo da Pilha
            self.top = self.top.next #Aqui, fazemos com que a referência do topo da Pilha passe para o próximo nó
            return removed_node.data #Aqui, retornamos o dado que estava na antiga referência da cabeça
            self._size -= 1 #Diminuindo o tamanho da Pilha
        #Caso contrário, iremos retornar um erro
        else:
            raise IndexError("The Stack is empty")

    def peek(self): #Aqui, apenas retornamos o dado que está no nó do topo da Pilha
        return self.top.data
    
    def __len__(self): #Aqui, estamos apenas retornando o tamanho da Pilha
        return self._size
    
    def __repr__(self): #Método para a representação da Pilha
        r = ""
        pointer = self.top
        while pointer is not None:
            r = r + str(pointer.data) + "\n"
        return r
    
    def __str__(self): #Método para a representação da Pilha
        return self.__repr__()
        