print('\n====' + 'Bem-Vindo ao restaurante do Wenderson Pereira Lopes!'.upper() + 4 * '=')
print(28*'=' + 'Menu'.upper() + 28*'=' + '\n' + '=' * 60)
print(2*" " + ' | Tamanho |' + ' Bife Acebolado (BA) |' + ' File de Frango (FF) |'
' \n' + " " * 3 +'|  P      |' + ' R$ 16,00            |'   + ' R$ 15,00            |'            
' \n' + " " * 3 +'|  M      |' + ' R$ 18,00            |'   + ' R$ 17,00            |'
' \n' + " " * 3 +'|  G      |' + ' R$ 22,00            |'   + ' R$ 21,00            |' 
' \n' + '=' * 60)

soma = 0 # Acumulador para soma do produto.
while True:
    
    sabor = input('\nQual  O Sabor (BA/FF): ')
    if sabor != 'BA' and sabor != 'FF':
        print('Sabor Inválido. Tente Novamente.')
        continue
    tamanho = input('Qual o Tamanho (P/M/G): ')   
    if tamanho != 'P' and tamanho != 'M'  and tamanho != 'G':
         print('Tamanho Inválido. Tente Novamente.')
         continue
    if sabor == 'BA': # Condicional para listagem de produtos disponíveis.
        if tamanho == 'P':
            vl = 16.00
        elif tamanho =='M':
            vl = 18.00
        else: 
            tamanho == 'G'
            vl = 22.00
    else: 
       sabor =='FF'
       if (tamanho == 'P'):
           vl = 15.00
       elif (tamanho == 'M'):
           vl = 17.00
       else:
           tamanho == "G"
           vl = 21.00
    soma+=vl # O valor que será armazenado e somado com o seguinte.
    print(f'Você Pediu {sabor} No Tamanho {tamanho}: R$ {vl:.2f}')
    resp = (input('\nDeseja Mais Alguma Coisa? (S/N) '))
    if resp == 'S':
         continue
    else:
        resp == 'N'
        break
print(f'\nO Valor A Ser Pago: R$ {soma:.2f}') 
print('\nObrigado!')
print ('Volte Sempre!')

