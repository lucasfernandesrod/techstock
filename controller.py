from datetime import date, timedelta
from model import Equipamento, EstoqueModel, Usuario


class EstoqueController:
    def __init__(self):
        #Aq fica tudo em memória, então os dados somem quando o servidor reinicia
        self.estoque_model = EstoqueModel()
        # Usuário fixo, só pra demonstração
        self.usuario = Usuario("admin", "1234")
        self.carregar_exemplos()

    def carregar_exemplos(self):
        # alguns equipamentos de exemplo pra quem abrir o site não ver a tela vazia
        hoje = date.today()
        exemplos = [
            ("NB-001", "Notebook Dell Latitude 5440", "Notebook", 8, 4200.00, 5100.00, "Dell",
             "DL5440-8821", "Novo", hoje - timedelta(days=60), 12),
            ("MN-002", "Monitor LG 24\"", "Monitor", 15, 650.00, 820.00, "LG",
             "LG24-55102", "Novo", hoje - timedelta(days=200), 12),
            ("TC-003", "Teclado Logitech K120", "Teclado", 30, 60.00, 89.90, "Logitech",
             "K120-30471", "Novo", hoje - timedelta(days=90), 6),
            ("IM-004", "Impressora HP LaserJet M111w", "Impressora", 3, 900.00, 1150.00, "HP",
             "HPM111-7730", "Usado", hoje - timedelta(days=345), 12),  # garantia acabando, aparece nos alertas
            ("MS-005", "Mouse sem fio Multilaser", "Mouse", 25, 35.00, 54.90, "Multilaser",
             "ML-MO277-118", "Em manutenção", hoje - timedelta(days=170), 6),
        ]
        for dados in exemplos:
            self.estoque_model.adicionar_produto(Equipamento(*dados))

    def login(self, username, password):
        return self.usuario.validar_login(username, password)

    def buscar_produto(self, id):
        return self.estoque_model.buscar_produto(id)

    def adicionar_produto(self, dados):
        # não deixa cadastrar dois equipamentos com o mesmo ID
        if self.buscar_produto(dados['id']):
            return False
        self.estoque_model.adicionar_produto(Equipamento(**dados))
        return True

    def editar_produto(self, id, dados):
        equipamento = self.buscar_produto(id)
        if not equipamento:
            return False
        for campo, valor in dados.items():
            if campo != 'id':  # o ID não muda na edição
                setattr(equipamento, campo, valor)
        return True

    def listar_produtos(self):
        return self.estoque_model.listar_produtos()

    def remover_produto(self, id):
        self.estoque_model.remover_produto(id)

    def equipamentos_garantia_proxima(self, dias_aviso=30):
        hoje = date.today()
        return [e for e in self.listar_produtos()
                if 0 <= (e.fim_garantia() - hoje).days <= dias_aviso]

    def registrar_venda(self, produto_id, quantidade):
        return self.estoque_model.registrar_venda(produto_id, quantidade)

    def historico(self):
        # mais recentes primeiro
        return list(reversed(self.estoque_model.movimentacoes))
