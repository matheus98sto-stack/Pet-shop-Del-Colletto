class Pets:
    def __init__(self, nome, especie, idade, peso):
        self.nome = nome
        self.especie = especie
        self.idade = idade
        self.peso = peso

    def dados_pets(self):
        return f'Pet: {self.nome}, {self.especie} , {self.idade} , {self.idade} , {self.peso}'
    
class Clientes:
    def __init__(self, nome, sobrenome, cpf, endereco, telefone):
        self.nome = nome
        self.sobrenome = sobrenome
        self.cpf = cpf
        self.endereco = endereco
        self.telefone = telefone 

    def dados_clientes(self):
        return f'Clientes: {self.nome}, {self.sobrenome}, {self.cpf}, {self.endereco}, {self.telefone}' 

class PetShop:
    def __init__(self):
        self.animais_cadastrados = []
        self.clientes_cadastrados = []

    def cadastrar_pets(self, novo_pet): 
        self.animais_cadastrados.append(novo_pet)

    def cadastrar_cliente(self, novo_cliente):
        self.clientes_cadastrados.append(novo_cliente)

    def listar_pets(self):
        for pet in self.animais_cadastrados:
            print(pet.dados_pets())

    def listar_clientes(self):
        for cliente in self.clientes_cadastrados:
            print(cliente.dados_clientes())              
    