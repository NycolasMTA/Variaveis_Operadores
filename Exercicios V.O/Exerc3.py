

Preco = int(input("Qual o preço do produto? "))
Frete = int(input("Quanto de frete tem esse produto? "))
Quantidade = int(input("Quantos produtos você deseja comprar? "))

multiplicacao = Preco * Quantidade
soma = multiplicacao + Frete

print("O total da compra foi R${:.2f}".format(soma))