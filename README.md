# TechStock – Controle de Estoque de TI
 
Sistema web para controlar o estoque de equipamentos de TI, feito em **Python com Flask**.
 
> Este foi o meu primeiro projeto no curso Técnico em Informática da Grau Técnico.
 
**Demonstração:** (https://techstock-nqhm.onrender.com/)
*(o primeiro acesso pode levar até 1 minuto para carregar)*
 
**Acesso de demonstração:** usuário `admin` · senha `1234`
 
![Tela de estoque](docs/print-estoque.png)
 
## Funcionalidades
- Cadastro, edição, remoção e listagem de equipamentos (categoria, quantidade, preços, fornecedor, número de série, status, data de aquisição e garantia)
- Registro de vendas com baixa automática no estoque
- Alertas de garantias que vencem nos próximos 30 dias
- Histórico de entradas e saídas
- Login para acessar o sistema
- Layout que funciona no computador e no celular
![Alertas de garantia](docs/print-alertas.png)
 
## Tecnologias
- Python 3
- Flask e Jinja2
- HTML e CSS
## Estrutura do projeto
O projeto é separado em camadas, num formato parecido com o MVC:
 
| Arquivo | O que faz |
|---|---|
| `model.py` | Classes do sistema (Equipamento, Movimentacao, EstoqueModel, Usuario) e os dados em memória |
| `controller.py` | Regras do sistema, como não deixar cadastrar ID repetido ou vender mais do que tem |
| `app.py` | Rotas, login e páginas |
| `templates/` | Páginas HTML (usam um `base.html` com o menu e o rodapé) |
| `static/style.css` | Visual do site |
 
## Como rodar no seu computador
```bash
pip install -r requirements.txt
python app.py
```
Depois é só abrir `http://127.0.0.1:5000/` e entrar com o usuário de demonstração.
 
## Limitações
- Os dados ficam só na memória, então voltam para os exemplos iniciais sempre que o servidor reinicia
- O login é fixo, só para demonstração
## Próximos passos
- Salvar os dados em um banco de dados
- Cadastro de usuários com senha criptografada
- Relatórios de vendas e de estoque
## Autor
**Lucas Rodrigues Fernandes** · [LinkedIn](link-do-linkedin)
 
