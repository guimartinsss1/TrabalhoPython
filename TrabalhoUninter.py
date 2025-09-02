

print("Bem vindo a loja do Guilherme Martins")
ValorParcelas = float
ValorPedido = float(input("Entre com o valor do pedido: "))
QuantidadeParcela = int(input("Entre com a quantidade de parcelas: "))
ValorParcelado = float




if QuantidadeParcela < 4:
    ValorParcelas = ValorPedido / QuantidadeParcela
    ValorParcelado = ValorPedido
elif QuantidadeParcela >= 4 and QuantidadeParcela < 6:
    ValorParcelas = (ValorPedido * 1.04) / QuantidadeParcela
    ValorParcelado = ValorPedido * 1.04 
elif QuantidadeParcela >= 6 and QuantidadeParcela < 9:
    ValorParcelas = (ValorPedido * 1.08) / QuantidadeParcela
    ValorParcelado = ValorPedido * 1.08
elif QuantidadeParcela >= 9 and QuantidadeParcela < 13:
    ValorParcelas = (ValorPedido * 1.16) / QuantidadeParcela
    ValorParcelado = ValorPedido * 1.16
else:
    QuantidadeParcela > 13
    ValorParcelas = (ValorPedido * 1.32) / QuantidadeParcela
    ValorParcelado = ValorPedido * 1.32  

print(f"O valor das parcelas é de: R${ValorParcelas:.2f}")
print(f"O valor total parcelado é de: R${ValorParcelado:.2f}")