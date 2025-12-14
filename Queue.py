#A Fila é uma estrutura de dados FIFO (First in, first out), ou seja, o primeiro a entrar é o primeiro a sair
#Aqui, vamos definir a estrutura base para a nossa Fila, o nó
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
#Agora, partiremos para a definição da estrutura da Fila
class Queue:
    def __init__(self):
        self._size = 0 #Aqui, vamos definir o tamanho da fila
        self.first = None #Aqui, vamos definir quem é o primeiro elemento da fila
        self.last = None #Aqui, vamos definir quem é o último elemento da fila
    
    def push(self, element): #Aqui, vamos definir o método para a inserção de elementos na Fila
        #Vamos declarar o nó com o elemento que será adicionado
        new_node = Node(element)
        #Em um primeiro caso, analisaremos se a fila está vazia:
        if self._size == 0:
            self.first = new_node
            self.last = new_node
        #Temos esse caso, pois como a fila está vazia, o elemento adicionado será o "primeiro"  e o "último"
        #ao mesmo tempo
        else:
            #No caso de já haver elementos na fila, o elemento adicionado chegará no final, ou seja, na posição last
            self.last.next = new_node #Conectando o restante da fila ao novo nó inserido
            self.last = new_node #Atribuindo a última posição ao novo nó que foi inserido
        self._size += 1 #Aumentando o tamanho da fila
    
    def pop(self): #Esse aqui será o método responsável por remover o primeiro elemento da fila e retorná-lo
        #Aqui, verificamos se a lista está vazia a partir do seu tamanho
        if self._size > 0:
            removed_element = self.first.data #Atribuindo o dado do nó que será removido a uma variável para retornamos depois
            self.first = self.first.next #Aqui, estamos mudando a referência do primeiro elemento, pois ele será removido da fila
            self._size -= 1 #Diminuindo o tamanho da fila
            return removed_element
        raise IndexError("The Queue is empty") #Aqui, estamos retornando o caso em que a fila está vazia
    
    def peek(self): #Esse será o método responsável por retornar o primeiro elemento da fila
        #Verificando se o primeiro elemento existe:
        if self.first is not None:
            returned_element = self.first.data
            return returned_element
        raise IndexError("The Queue is empty") #Aqui, estamos retornando o caso em que a fila está vazia
    
    def __len__(self): #Função para o retorno do tamanho da fila
        return self._size
    
    def __repr__(self): #Função para a representação da fila
        if self._size > 0:
            r = ""
            pointer = self.first
            while pointer is not None:
                r = r + str(pointer.data) + " "
                pointer = pointer.next
            return r
        raise IndexError("The Queue is empty")

    def __str__(self): #Função para a representação da fila
        return self.__repr__()
    
        
