'''Descrição
Crie uma classe Pedido que represente um pedido em um restaurante, contendo os itens pedidos e um método para calcular o valor total da conta.

Entrada
Lista de itens e seus respectivos preços.
Saída
O valor total da conta.
Exemplos
A tabela abaixo apresenta exemplos com alguns dados de entrada e suas respectivas saídas esperadas. Certifique-se de testar seu programa com esses exemplos e com outros casos possíveis.

Entrada	Saída
2
Pizza 40.00
Suco 7.50	47.50
3
Hamburguer 15.50
Refrigerante 5.00
Batata 8.00	28.50
4
Café 4.50
Pão de queijo 6.00
Bolo 10.25
Chá 3.75	24.50
Atenção: É extremamente importante que as entradas e saídas sejam exatamente iguais às descritas na descrição do desafio de código.

Os desafios apresentados aqui têm como objetivo principal exercitar os conceitos aprendidos e proporcionar um primeiro contato com lógica de programação. Caso não tenha experiência em programação, utilize o template disponível e preencha com os conceitos aprendidos. Para resetar o template, basta clicar em “Restart Code”. '''


class Pedido:
    def __init__(self):
        self.itens = []  
    
    # Método para adicionar item à lista de preços
    def adicionar_item(self, preco):
        self.itens.append(preco)

    # Método para calcular o total da conta
    def calcular_total(self):
        return sum(self.itens)

# Entrada da quantidade de itens
quantidade_pedidos = int(input().strip())

# Criando o pedido
pedido = Pedido()

# Lendo os itens
for _ in range(quantidade_pedidos):
    entrada = input().strip()
    nome, preco = entrada.rsplit(" ", 1)  # separa o último elemento como preço
    pedido.adicionar_item(float(preco))   # adiciona o preço convertido em float

# Exibindo o total formatado com duas casas decimais
total = pedido.calcular_total()
print(f"{total:.2f}")
