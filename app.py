import os
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, session
from controller import EstoqueController

app = Flask(__name__)
# no servidor a chave vem de uma variável de ambiente, aqui no PC usa essa mesma
app.secret_key = os.environ.get('SECRET_KEY', 'chave-de-desenvolvimento')

controller = EstoqueController()


@app.template_filter('data')
def formatar_data(data):
    return data.strftime('%d/%m/%Y') if data else ""


@app.template_filter('dinheiro')
def formatar_dinheiro(valor):
    # 1234.5 -> R$ 1.234,50
    return "R$ " + f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


@app.before_request
def verificar_login():
    # qualquer página, menos o login e o css, precisa estar logado
    if request.endpoint not in ('login', 'static') and 'username' not in session:
        return redirect(url_for('login'))


def dados_do_formulario():
    # usado tanto no cadastro quanto na edição
    f = request.form
    return {
        'id': f.get('id', '').strip(),
        'nome': f['nome'].strip(),
        'categoria': f['categoria'],
        'quantidade': int(f['quantidade']),
        'preco_compra': float(f['preco_compra']),
        'preco_venda': float(f['preco_venda']),
        'fornecedor': f['fornecedor'].strip(),
        'numero_serie': f['numero_serie'].strip(),
        'status': f['status'],
        'data_aquisicao': datetime.strptime(f['data_aquisicao'], "%Y-%m-%d").date(),
        'garantia_meses': int(f['garantia_meses']),
    }


@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if controller.login(username, password):
            session['username'] = username
            return redirect(url_for('index'))
        return render_template('login.html', erro="Usuário ou senha inválidos")
    return render_template('login.html')


@app.route('/index')
def index():
    return render_template('index.html', produtos=controller.listar_produtos())


@app.route('/adicionar', methods=['GET', 'POST'])
def adicionar():
    if request.method == 'POST':
        try:
            dados = dados_do_formulario()
        except ValueError:
            return render_template('cadastro.html', erro="Confira os números e a data digitados.")
        if not controller.adicionar_produto(dados):
            return render_template('cadastro.html', erro="Já existe um equipamento com esse ID.")
        return redirect(url_for('index'))
    return render_template('cadastro.html')


@app.route('/editar/<id>', methods=['GET', 'POST'])
def editar(id):
    equipamento = controller.buscar_produto(id)
    if not equipamento:
        return redirect(url_for('index'))

    if request.method == 'POST':
        try:
            controller.editar_produto(id, dados_do_formulario())
        except ValueError:
            return render_template('editar.html', equipamento=equipamento,
                                   erro="Confira os números e a data digitados.")
        return redirect(url_for('index'))

    return render_template('editar.html', equipamento=equipamento)


@app.route('/remover/<id>', methods=['POST'])
def remover(id):
    controller.remover_produto(id)
    return redirect(url_for('index'))


@app.route('/alertas')
def alertas():
    return render_template('alertas.html', equipamentos=controller.equipamentos_garantia_proxima())


@app.route('/vender', methods=['GET', 'POST'])
def vender():
    if request.method == 'POST':
        try:
            quantidade = int(request.form['quantidade'])
        except ValueError:
            quantidade = 0
        if controller.registrar_venda(request.form['id'], quantidade):
            return redirect(url_for('index'))
        return render_template('vender.html', produtos=controller.listar_produtos(),
                               erro="Estoque insuficiente ou produto não encontrado.")
    return render_template('vender.html', produtos=controller.listar_produtos())


@app.route('/historico')
def historico():
    return render_template('historico.html', movimentacoes=controller.historico())


@app.route('/logout')
def logout():
    session.pop('username', None)
    return redirect(url_for('login'))


if __name__ == '__main__':
    app.run(debug=True)
