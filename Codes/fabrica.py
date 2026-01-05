def frete():

        print('\nTipos De Frete:\n')
        print('1 - Frete Por Transportadora R$: 100,00')
        print('2 - Frete Por Sedex R$ 200,00')
        print('0 - Retirar Pedido Na Fabrica R$ 0.00')  
        
        while True:
           
            try:
               
               ft = int(input('\nQual Frete Você Deseja: '))
               if ft == 1:
                return 100 # A escolha da opção de frete retorna o valor inteiro. 
               elif ft == 2:
                return 200
               if ft == 0:
                   return 0
               else:
                   print('Opção Inválida. Tente Novamente.')
             
            except ValueError:# Caso o usuário digite 'stg' ao invés de um número 'int'.
                print('Dígito Inválido. Tente Novamente')

def escolha_modelo():
   
   while True:
   
     modelo = input('\nQual Modelo Você Deseja: ')

     if  modelo == 'MCS':
         return 1.80 # Retorna o valor do modelo escolhido pelo usuário. 
     elif modelo == 'MLS':
         return 2.10
     elif modelo == 'MCE':
         return 2.90
     if modelo == 'MLC':
         return 3.10
     else:
         print('Modelo Inválido. Tente Novamente.')
        
def num_camisetas ():
   
   while True:
        
        try:

            qtd = int(input('\nInsira A Quantidade de Camisetas: '))
            if qtd <= 0:
                print('Quantidade Inválida. Insira Novamente.')
                continue
            
            if qtd < 20:              
                  return qtd - 0.00 * qtd           
            elif qtd >= 20 and qtd < 200:        
                  return qtd - 0.05 * qtd # Retorna o valor com aplicação do desconto.
            elif qtd >= 200 and qtd < 2000:
                  return qtd - 0.07 * qtd
            if qtd >= 2000 and qtd <= 20000:
                  return qtd - 0.12 * qtd
            else: 
                qtd > 20000
                print('Não Aceitamos Pedido Nessa Quantidade De Camisetas')
                print('Por Favor, Insira A Quantidade Novamente.')         
                continue
            
        except ValueError:
           print('Digito Inválido. Tente Novamente.')  

#Programa Principal

print('\n+'+ 20 * '-','Seja Bem-Vindo À Fabrica de Camisetas Do Wenderson Pereiera Lopes!'.upper(),
           18* '-'+'+')
print('\nModelos disponíveis:\n'.upper(),'\nMCS - Manga Curta Simples','\nMLS - Manga Longa Simples')
print('MCE - Manga Curta Com Estampa', '\nMLC - Manga Longa Com Estampa\n')
print('+' + 106*'-'+'+')

total = (escolha_modelo() * num_camisetas()) + frete()
print(f'\nO Valor Total A Pagar: R$ {total:.2f}')

