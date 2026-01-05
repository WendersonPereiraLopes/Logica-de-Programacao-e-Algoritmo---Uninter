print('\nBem-vindo a loja do Wenderson Pereira Lopes!'.upper())
vl_pedido = float(input('\nQual O Valor Total Do Pedido R$: ')) # Utilizição de casting para conversão de tipo.
qtd_parcela = int(input('Qual A Quantidade De Parcelas: ') )

if(qtd_parcela <= 4): #Abertura da condicional. 
    juros = 0
    valor_parcela = vl_pedido * (1 + juros)/qtd_parcela
    valor_total_parcelado = valor_parcela * qtd_parcela
    print(f'Valor Das Parecelas R$: {valor_parcela:.2f}')
    print(f'Valor Total Parcelado R$: {valor_total_parcelado:.2f}\n')
elif(qtd_parcela >= 4 and qtd_parcela < 6):
    juros = 0.04
    valor_parcela = vl_pedido * (1 + juros)/qtd_parcela
    valor_total_parcelado = valor_parcela * qtd_parcela
    print(f'Valor Das Parcelas R$: {valor_parcela:.2f}')
    print(f'Valor Total Parcelado R$: {valor_total_parcelado:.2f}\n')
elif(qtd_parcela >= 6 and qtd_parcela < 9): #Utilizição do operador lógico para verificar se a relação é verdadeira ou falsa. 
    juros = 0.08
    valor_parcela = vl_pedido * (1 + juros)/qtd_parcela
    valor_total_parcelado = valor_parcela * qtd_parcela
    print(f'Valor Das Parecelas R$: {valor_parcela:.2f}')
    print(f'Valor Total Parcelado R$: {valor_total_parcelado:.2f}\n')
elif(qtd_parcela >= 9 and qtd_parcela < 13):
    juros = 0.16   
    valor_parcela = vl_pedido * (1 + juros)/qtd_parcela
    valor_total_parcelado = valor_parcela * qtd_parcela
    print(f'Valor Das Parcelas R$: {valor_parcela:.2f}')
    print(f'Valor Total Parcelado R$: {valor_total_parcelado:.2f}\n') #Utilização de f-string com limitador de duas casas decimais. 
else:
    (qtd_parcela >= 13)
    juros = 0.32
    valor_parcela = vl_pedido * (1 + juros)/qtd_parcela
    valor_total_parcelado = valor_parcela * qtd_parcela
    print(f'Valor Da Parcelas R$: {valor_parcela:.2f}')
    print(f'Valor Total Parcelado R$: {valor_total_parcelado:.2f}\n')
