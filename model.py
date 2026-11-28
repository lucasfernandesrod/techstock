from datetime import date, timedelta


#Aq vai representar um equipamento no estoque, com seus atributos e métodos
class Equipamento:
    def __init__(self, id, nome, categoria, quantidade, preco_compra, preco_venda, fornecedor,
                 numero_serie, status, data_aquisicao, garantia_meses):
        self.id = id
        self.nome = nome
        self.categoria = categoria
        self.quantidade = quantidade
        self.preco_compra = preco_compra
        self.preco_venda = preco_venda
        self.fornecedor = fornecedor
        self.numero_serie = numero_serie
        self.status = status  # Ex: "Novo", "Usado", "Em manutenção"
        self.data_aquisicao = data_aquisicao
        self.garantia_meses = garantia_meses

    def fim_garantia(self):
        # conta cada mês como 30 dias, pra simplificar
        return self.data_aquisicao + timedelta(days=30 * self.garantia_meses)


#Aq vai representar uma movimentação no estoque, seja entrada (cadastro) ou saída (venda)
class Movimentacao:
    def __init__(self, produto_id, nome, tipo, quantidade):
        self.produto_id = produto_id
        self.nome = nome  # guardo o nome pra não sumir do histórico se o produto for removido
        self.tipo = tipo
        self.quantidade = quantidade
        self.data = date.today()


#Aq vai representar o modelo que vai gerenciar os dados de estoque e movimentações
class EstoqueModel:
    def __init__(self):
        self.produtos = []
        self.movimentacoes = []

    def buscar_produto(self, id):
        return next((p for p in self.produtos if p.id == id), None)

    def adicionar_produto(self, equipamento):
        self.produtos.append(equipamento)
        self.movimentacoes.append(
            Movimentacao(equipamento.id, equipamento.nome, 'Entrada', equipamento.quantidade))

    def listar_produtos(self):
        return self.produtos

    def remover_produto(self, id):
        self.produtos = [p for p in self.produtos if p.id != id]

    def registrar_venda(self, produto_id, quantidade):
        produto = self.buscar_produto(produto_id)
        if produto and 0 < quantidade <= produto.quantidade:
            produto.quantidade -= quantidade
            self.movimentacoes.append(Movimentacao(produto.id, produto.nome, 'Saída', quantidade))
            return True
        return False


class Usuario:
    def __init__(self, username, password):
        self.username = username
        self.password = password

    def validar_login(self, username, password):
        return self.username == username and self.password == password
