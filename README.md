# TechStock – Controle de Estoque de TI

Sistema web para gerenciamento de estoque de equipamentos de TI, desenvolvido em **Python com Flask** como projeto do curso Técnico em Informática.

🔗 **Demonstração:** [link do Render]
*(o primeiro acesso pode levar até 1 minuto para carregar)*
🔑 **Acesso de demonstração:** usuário `admin` · senha `1234`

![Tela do sistema](docs/print-listagem.png)

## Funcionalidades
- Cadastro, edição, remoção e listagem de equipamentos (categoria, quantidade, preços, fornecedor, número de série, status, aquisição e garantia)
- Registro de vendas com atualização automática do estoque
- Alertas de garantias próximas do vencimento
- Histórico de movimentações de estoque
- Login com proteção das páginas do sistema
- Interface responsiva com templates Jinja2

## Tecnologias
- Python 3
- Flask e Jinja2
- Sessões do Flask para autenticação

## Estrutura do projeto
O projeto segue uma separação inspirada no padrão MVC:

| Arquivo | Responsabilidade |
|---|---|
| `model.py` | Classes de domínio (Equipamento, Movimentação, EstoqueModel, Usuário) e dados em memória |
| `controller.py` | Regras de negócio e preparação dos dados para as telas |
| `app.py` | Rotas, requisições, sessões e renderização das páginas |
| `templates/` | Páginas HTML (login, cadastro, listagem, edição, alertas e vendas) |

## Como executar localmente
```bash
pip install -r requirements.txt
python app.py
```
Acesse `http://127.0.0.1:5000/` e entre com o usuário de demonstração.

## Limitações e próximos passos
- Os dados ficam apenas em memória e são reiniciados quando o sistema é reiniciado
- A autenticação é simples, voltada para demonstração
- Melhorias planejadas: banco de dados, autenticação com senhas criptografadas e novos relatórios

## Autor
**Lucas Rodrigues Fernandes** · [LinkedIn](link-do-linkedin)
