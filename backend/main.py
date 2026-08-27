from models import Pets, Clientes, PetShop

app = PetShop()

while True: 
    print('PetShop')
    tipo = input('')

    if tipo.lower() == 'novo cliente':
        print('Insira os dados do cliente')
        nome = input('nome: ')
        sobrenome = input('sobrenome: ')
        cpf = input('cpf: ')
        endereco = input('enderco: ')
        telefone = input('telefone: ')
        novo_cliente = Clientes(nome, sobrenome, cpf, endereco, telefone)
        app.cadastrar_cliente(novo_cliente)
        app.listar_clientes()
        sair = input('Confirmar com "Ok: ')

        if sair.lower(): 
            break
   