lista_funcionarios = []
id_global = 3277863

# função de cadastrar funcionário.
def cadastrar_funcionarios(id):

    print('=' * 23, 'MENU CADASTRAR FUNCIONÁRIO', '=' * 23)
    
    print(f'ID Do Funcionário: {id}')
    nome = input('Insira O Nome Do Funcionário: ').upper()
    setor  = input('Insira O Setor Do Funcionário: ').upper()
    salario = float(input ('Insira O Salário Do Funcionário: '))
    funcionario = {'Id':id, 'Nome':nome, 'Setor':setor, 'Salario':salario}
    #irá adicionar uma cópia do dicionário dentro da lista. 
    lista_funcionarios.append(funcionario.copy())
         
# função consultar funcionário.         
def consultar_funcionarios():

    while True:
         
         print('=' * 23, 'MENU CONSULTAR FUNCIONÁRIO', '=' * 23)
         print('\n1 - Consultar Todos','\n2 - Consultar Por Id')
         print('3 - Consultar Por Setor','\n4 - Retornar Ao Menu\n')

         try:
               print('=' * 74)
               opc = int(input('Digite Qual Opção Você Deseja: '))
               print('=' * 74)
               if opc == 1:
                # Irá selecionar todos os funcionário cadatrados.
                for funcionario in lista_funcionarios:
                    for chave in funcionario:
                        print(f'{chave}: {funcionario[chave]}')
                        
               elif opc == 2:
                   id_info = int(input('Informe o Id Do Funcionário: '))
                   print('=' * 74)
                   for funcionario in lista_funcionarios:
                        if funcionario['Id'] == id_info:
                            for chave in funcionario:
                                print(f'{chave}: {funcionario[chave]}')                   
               elif opc == 3:
                   setor_info = input('Informe o Setor Do Funcionário: ').upper()
                   print('=' * 74)
                   for funcionario in lista_funcionarios:
                        if funcionario['Setor'] == setor_info:
                            for chave in funcionario:
                                print(f'{chave}: {funcionario[chave]}')
               elif opc == 4:
                   break
               else:
                    print('Opção Inválida. Tente Novamente.\n')
         except ValueError:
                    print('Digito Inválido. Tente Novamente.\n')
# função remover funcionário.
def remover_funcionario():
   
    while True:
        remove_funcionario = int(input('Insira o Id do Funcionário: '))
        print('=' * 74)
        for funcionario in lista_funcionarios:
            if funcionario['Id'] == remove_funcionario:
               lista_funcionarios.remove(funcionario)
               print('Funcionário Removido com Sucesso!')
               return
            else:
                print('Id Inválido. Tente Novamente.')
                continue

#CÓDIGO PRINCIPAL!
print('=' * 74)
print('=' * 10,'Seja Bem-Vindo A Empresa Do Wenderson Pereira Lopes!','=' * 10)

while True:
     
     print('=' * 29, 'MENU PRINCIPAL', '=' * 29)
     print('\n' *2 +'1 - Cadastrar Funcionários', '\n2 - Consultar Funcionário(s)')
     print('3 - Remover Funcionário', '\n4 - Sair', '\n' * 2 + '=' * 74)

     try:
        opcao = int(input('Digite Qual Opção Você Deseja: '))
        print('=' * 74)
        if opcao == 1:
           cadastrar_funcionarios(id_global)
           id_global += 1
        elif opcao == 2:
           consultar_funcionarios()
        elif opcao == 3:
            remover_funcionario()
        elif opcao == 4:
            break
        else:
            print('Opção Inválida. Tente Novamente.\n')
     except ValueError:
            print('Digito Inválido. Tente Novamente.\n')
         
