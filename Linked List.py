#A classe Node é responsável por criar o nó, ou seja, a estrutura básica das listas encadeadas
#É esse elemento que permite o encadeamento dos elementos da lista

class Node:
    def __init__(self, data):
        self.data = data #Refere-se ao dado armazenado no nó
        self.next = None #Refere-se à referência ao próximo elemento da lista

#Agora vamos para a criação da nossa lista encadeada, a estrutura principal de referência para os nós

class LinkedList:
    def __init__(self, head):
        self.head = head #Aqui temos a base da LinkedList, é o primeiro elemento da lista
        self._size = 0 #Aqui temos a referência para o tamanho da lista

    def append(self, element): #Com esse método, vamos introduzir um elemento ao final da lista
        #Para realizar a inserção, temos que nos atentar a 2 casos:
        #1. No caso da lista vazia, o elemento adicionado será a própria cabeça
        #2. Caso a lista já possua elementos, precisamos percorrer a lista até o último nó para
        #poder adicionar o novo elemento.

        #Criando o elemento que será adicionado a partir do nó
        node = Node(element)
        #Caso da lista vazia:
        if self.head is None:
            self.head = node #Atribuimos o nó ao primeiro elemento, ou seja, à cabeça
            self._size += 1 #Atualizando o tamanho da lista

        else:
            pointer = self.head #Aqui, criamos uma variável que servirá como ponteiro, ou seja, a sua
            #referência será a cabeça e ela irá percorrer a lista até a posição necessária
            while pointer.next is not None:
                pointer =  pointer.next
            return pointer #Ao percorrer a lista, pointer irá parar justamente na última posição da lista
            #Agora, vamos relacionar a próxima referência ao nó que será adicionado
            pointer.next = node
            self._size += 1
    
    def __len__(self): #Nesta função, iremos retornar o tamanho da lista 
        return self._size
    
    #A partir daqui, iremos focar nas funções de retorno e modificação da lista, ou seja, as funções
    #set e get:

    def __getitem__(self, index): #Aqui, queremos obter como retorno o elemento que está na posição
    #que foi passada como argumento no parâmetro index
        pointer = self.head #Temos aqui a variável ponteiro que irá percorrer a lista até a posição determinada
        for counter in range (index):
            #Utilizamos a estrutura de repetição for porque sabemos até qual posição queremos ir
            if pointer.next is not None:
                pointer = pointer.next #Desse modo, o ponteiro continua se deslocando para a posição determinada
            else:
                raise IndexError("List index is out of range") #Nesse ponto, queremos definir que caso o index digitado
                #pelo usuário não contenha nenhum elemento, será retornado esse erro
        #A partir daqui, iremos fazer uma segunda verificação, que será o caso em que a lista possui n elementos e o
        #usuário pediu a posição n, de modo que ainda não será retornado o IndexError
        if pointer is not None:
            #Aqui verificamos novamente se o laço em que o ponteiro pointer parou não está vazio
            return pointer.data
        #Caso contrário, ou seja, o nó é vazio, retornamos o IndexError
        raise IndexError("List index is out of range")

    def __setitem__(self, index, element): #Nesta função, queremos substituir um elemento em uma determinada posição
        #Primeiramente, vamos definir uma variável ponteiro para percorrer a lista até a posição que foi passada como
        #argumento da função
        pointer = self.head #Aqui, temos a variável que será utilizada como ponteiro
        #Utilizaremos a estrutura for pois, novamente, sabemos até que posição queremos ir
        for counter in range (index):
            #Agora, faremos a verificação de continuidade dos nós
            if pointer.next is not None:
                pointer = pointer.next
            else:
                raise IndexError("List index is out of range")
            #A estrutura é a mesma, ou seja, no primeiro caso, damos continuidade ao fluxo caso haja um próximo nó
            #porém, caso não haja, retornamos o IndexError
        #Agora, iremos , novamente, reforçar a nossa verificação
        if pointer is not None:
            pointer.data = element
        else:
            raise IndexError("List index is out of range")
        
    def index(self, element): #Nesta função, iremos retornar a posição de um determinado elemento que foi passado como 
    #argumento
        #A lógica aqui é percorrermos a lista até encontrar o elemento determinado e, assim, retornar sua posição
        pointer = self.head #Aqui temos a variável ponteiro que irá percorrer a lista
        position = 0 #Aqui temos a variável de representação da posição
        while pointer.next is not None:
            if pointer.data == element:
                return position
            pointer = pointer.next
            position += 1
        #Caso tenhamos percorrido toda a lista e mesmo assim não o encontramos, significa dizer que o item está fora 
        #da lista, portanto, temos que retornar um erro
        raise ValueError(f"{element} is not in list")
                        
    #Agora, vamos criar as funções de insert e remove que nos permitem inserir e remover itens da lista em qualquer posição
    
    def insert(self, index, element): #Nessa função, passamos como argumentos a posição  em que queremos inserir e o dado que será inserido
        new_node = Node(element) #Aqui, criamos o novo nó que será inserido
        #A ideia principal em inserir um elemento é fazer as conexões entre o nó antecessor e novo nó e também entre o next do nó
        #que está sendo inserido com o nó que vem após ele para que nós não percamos a referência
        #Vamos começar com um caso base, que seria inserir o novo nó na cabeça ou em uma lista vazia
        if index == 0:
            new_node.next = self.head #Aqui, estamos fazendo com que o next do novo nó aponte para a antiga cabeça da lista
            self.head = new_node #Aqui, fazemos com que o novo nó se torne a cabeça da lista
        #Agora vamos considerar o caso em que estamos inserindo em uma posição qualquer diferente da cabeça
        else:
            pointer = self.head #Definimos a variável ponteiro que irá percorrer a lista
            #Como sabemos até qual posição devemos ir, utilizaremos a estrutura for para repetição
            for counter in range(index-1):
            #O detalhe aqui é que nós queremos ir até o antecessor da posição onde nós queremos inserir o nó, de modo que possamos
            #ajustar a partir dele as referências para a inserção do nó
                if pointer.next is not None:
                    pointer = pointer.next #Desse modo, temos o fluxo do ponteiro pela lista
                else:
                    #Para o caso em que não encontramos a posição passada como argumento
                    raise IndexError("List index is out of range")
            return pointer #Aqui, garantimos que vamos estar na posição desejada na lista
        #Agora, podemos fazer as associações necessárias para a inserção do elemento
        new_node.next = pointer.next #Com isso, fazemos com que o next do nó inserido seja o next do seu antecessor, ou seja, mantemos 
        #a continuidade da lista, pois o next do antecessor seria o próximo elemento que viria na lista. Caso não fizessemos isso, o next
        #do meu novo nó inserido seria None, fazendo com que perdessemos o restante da lista
        pointer.next = new_node
        self._size += 1 #Aqui, atualizamos o tamanho da lista

        def remove(self, element): #Nessa função, passamos como argumento o elemento que queremos remover
            #A lógica dessa função é remover todas as referências a um determinado nó, ou seja, vamos ter que analisar o antecessor do nó
            #removido e também atualizar a referência que esse nó possuia em relação ao próximo nó da lista
            #Vamos partir dos casos mais simples para o mais complexo
            if self.head is None:
                #Aqui, estamos avaliando o caso em que a lista está vazia, portanto, iremos retornar uma exceção
                raise ValueError(f"{element} is not in list")
            elif self.head.data == element:
                #Nesse caso, estamos avaliando a situção em que o elemento a ser removido é a cabeça, ou seja, precisamos transferir essa
                #propriedade para o termo subsequente
                self.head = self.head.next #Aqui, transferimos a cabeça da lista para a referência do próximo elemento
            else:
                #Agora, iremos para o caso em que queremos remover um elemento que está em uma outra posição qualquer
                ancestor = self.head #Aqui, definimos o primeiro ponteiro que irá partir da cabeça para termos uma referência de termo anterior
                pointer  = self.head.next #Aqui, definimos o segundo ponteiro que irá partir do elemento posterior a cabeça para termos uma referência
                #de termo posterior 
                #O nosso objetivo agora é que, ao remover o nó, façamos as devidas associações entre os termos anterior e posterior
                while pointer.next is not None:
                    #Estamos percorrendo a lista a partir do elemento mais a frente, que é o pointer
                    if pointer.data == element:
                        #Aqui, estamos verificando se chegamos ao nó correspondente para refazer as associações e então remover o nó pretendido
                        ancestor.next = pointer.next #Aqui, fazemos com que a referência next do nó antecessor aponte para o next do nó que será removido, assim
                        #garantindo a continuidade da lista 
                        pointer.next = None #Aqui, fazemos com que o nó que está sendo removido perca seu vínculo com a lista
                    #Caso não tenhamos chegado ao nó pretendido, continuamos o percorrimento da lista
                    ancestor.next = pointer #Aqui estamos fazendo o ancestor andar, já que o pointer está uma posição na frente
                    pointer = pointer.next #Aqui estamos fazendo o pointer andar para o próximo elemento
    
    #Agora, vamos definir métodos para representar a nossa Lista Encadeada:

        def __repr__(self):
            r = ""
            pointer = self.head
            while(pointer):
                r = r + str(pointer.data) + " -> "
                pointer = pointer.next
            return r
        
        def __str__(self):
            return self.__repr__()
