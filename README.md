# 📝 Sistema de Comentários para Blog

Um sistema completo de blog com gerenciamento de posts e moderação de comentários, construído com Flask, Python e SQLite.

## 🎯 Descrição do Projeto

Este projeto é uma plataforma de blog totalmente funcional que permite:
- Criação, edição e exclusão de posts (somente administradores)
- Visualização pública de posts
- Sistema de comentários para visitantes
- Painel de moderação para administradores
- Interface web responsiva e moderna
- Segurança com hash de senhas usando bcrypt

## ✨ Funcionalidades

### Para Visitantes
- ✅ Visualizar todos os posts do blog
- ✅ Ler posts completos com comentários aprovados
- ✅ Adicionar comentários aos posts
- ✅ Interface limpa e responsiva

### Para Administradores
- ✅ Login seguro com autenticação
- ✅ Criar, editar e excluir posts
- ✅ Visualizar painel de controle (dashboard)
- ✅ Moderar comentários (aprovar ou excluir)
- ✅ Ver estatísticas de posts e comentários pendentes

## 🛠️ Tecnologias Utilizadas

- **Backend**: Python 3.x, Flask
- **Banco de Dados**: SQLite
- **Segurança**: bcrypt (hash de senhas)
- **Frontend**: HTML5, CSS3, JavaScript
- **Arquitetura**: MVC (Model-View-Controller)

## 📁 Estrutura do Projeto

```
blog-comment-system/
├── app/
│   ├── main.py              # Ponto de entrada da aplicação
│   ├── routes.py            # Rotas e endpoints do Flask
│   ├── controller.py        # Lógica de negócios
│   ├── models.py            # Modelos de dados (Post, Comment, Admin)
│   ├── database.py          # Configuração e conexão do banco de dados
│   ├── utils.py             # Funções auxiliares e validações
│   ├── templates/           # Templates HTML
│   │   ├── base.html        # Template base
│   │   ├── index.html       # Página inicial
│   │   ├── post.html        # Visualização de post
│   │   ├── comment.html     # Formulário de comentário
│   │   ├── login.html       # Login de administrador
│   │   ├── dashboard.html   # Painel administrativo
│   │   └── post_form.html   # Formulário de post
│   └── static/
│       └── style.css        # Estilos CSS
├── requirements.txt         # Dependências do projeto
├── .gitignore              # Arquivos ignorados pelo Git
└── README.md               # Este arquivo
```

## 🚀 Como Instalar

### Pré-requisitos

- Python 3.8 ou superior
- pip (gerenciador de pacotes Python)

### Passo a Passo

1. **Clone o repositório**
```bash
git clone https://github.com/seu-usuario/blog-comment-system.git
cd blog-comment-system
```

2. **Crie um ambiente virtual (recomendado)**
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

3. **Instale as dependências**
```bash
pip install -r requirements.txt
```

4. **Execute a aplicação**
```bash
# Opção 1: Usando o script run.py (recomendado)
python run.py

# Opção 2: Usando módulo Python
python -m app.main

# Opção 3: Diretamente (requer path correto)
python app/main.py
```

5. **Acesse a aplicação**

Abra seu navegador e acesse: `http://127.0.0.1:5000`

## 🔐 Credenciais Padrão

**Usuário Administrador:**
- **Username**: admin
- **Senha**: admin123

⚠️ **IMPORTANTE**: Altere a senha padrão após o primeiro login em um ambiente de produção!

## 📖 Como Usar

### Para Visitantes

1. **Visualizar Posts**: Acesse a página inicial para ver todos os posts
2. **Ler Post Completo**: Clique em "Read More" para visualizar o post completo
3. **Adicionar Comentário**: Clique em "Add Comment" e preencha o formulário
4. **Aguardar Aprovação**: Seu comentário aparecerá após ser aprovado pelo administrador

### Para Administradores

1. **Fazer Login**: Acesse `/login` e use as credenciais de administrador
2. **Acessar Dashboard**: Clique em "Dashboard" no menu de navegação
3. **Criar Post**: No dashboard, clique em "+ New Post"
4. **Editar Post**: Clique em "Edit" na tabela de posts
5. **Excluir Post**: Clique em "Delete" (confirmação será solicitada)
6. **Moderar Comentários**: Na seção "Pending Comments", aprove ou exclua comentários

## 🗄️ Estrutura do Banco de Dados

### Tabela `posts`
- `id` (INTEGER): Chave primária
- `title` (TEXT): Título do post
- `content` (TEXT): Conteúdo do post
- `author` (TEXT): Nome do autor
- `created_at` (TIMESTAMP): Data de criação
- `updated_at` (TIMESTAMP): Data da última atualização

### Tabela `comments`
- `id` (INTEGER): Chave primária
- `post_id` (INTEGER): Referência ao post
- `author_name` (TEXT): Nome do autor do comentário
- `author_email` (TEXT): Email do autor
- `content` (TEXT): Conteúdo do comentário
- `approved` (BOOLEAN): Status de aprovação
- `created_at` (TIMESTAMP): Data de criação

### Tabela `admins`
- `id` (INTEGER): Chave primária
- `username` (TEXT): Nome de usuário único
- `password_hash` (TEXT): Hash da senha (bcrypt)
- `created_at` (TIMESTAMP): Data de criação

## 🔒 Segurança

- **Hash de Senhas**: Todas as senhas são criptografadas com bcrypt
- **Autenticação**: Rotas administrativas protegidas com decoradores
- **Validação de Dados**: Validação de entrada em formulários
- **Sanitização**: Limpeza de dados de entrada para prevenir XSS básico
- **Session Management**: Gerenciamento seguro de sessões Flask

## 🎨 Recursos de Interface

- **Design Responsivo**: Funciona em dispositivos móveis, tablets e desktops
- **Mensagens Flash**: Feedback visual para ações do usuário
- **Animações Suaves**: Transições e efeitos hover
- **Cores Modernas**: Paleta de cores profissional
- **Tipografia Limpa**: Fontes legíveis e hierarquia visual clara

## 🧪 Desenvolvimento

### Estrutura Modular

O projeto segue o padrão MVC:
- **Models** (`models.py`): Define estruturas de dados
- **Views** (`templates/`): Interface do usuário
- **Controllers** (`controller.py`, `routes.py`): Lógica de aplicação

### Extensibilidade

Para adicionar novos recursos:

1. **Novo Model**: Adicione classes em `models.py`
2. **Nova Tabela**: Atualize `database.py`
3. **Nova Lógica**: Implemente em `controller.py`
4. **Nova Rota**: Adicione em `routes.py`
5. **Nova View**: Crie template em `templates/`

## 📝 Notas de Produção

Antes de fazer deploy em produção:

1. **Altere a Secret Key**:
   - Em `routes.py`, mude `app.secret_key` para uma chave aleatória segura

2. **Desabilite Debug Mode**:
   - Em `main.py`, mude `debug=True` para `debug=False`

3. **Use um Servidor WSGI**:
   - Considere usar Gunicorn ou uWSGI ao invés do servidor de desenvolvimento

4. **Configure Variáveis de Ambiente**:
   - Use variáveis de ambiente para credenciais e configurações sensíveis

5. **Adicione HTTPS**:
   - Use um proxy reverso como Nginx com certificado SSL

6. **Backup do Banco de Dados**:
   - Configure backups regulares do arquivo `blog.db`

## 🤝 Contribuindo

Contribuições são bem-vindas! Para contribuir:

1. Faça um Fork do projeto
2. Crie uma branch para sua feature (`git checkout -b feature/NovaFuncionalidade`)
3. Commit suas mudanças (`git commit -m 'Adiciona nova funcionalidade'`)
4. Push para a branch (`git push origin feature/NovaFuncionalidade`)
5. Abra um Pull Request

## 📄 Licença

Este projeto é de código aberto e está disponível sob a licença MIT.

## 📧 Contato

Para questões, sugestões ou problemas, abra uma issue no GitHub.

---

**Desenvolvido com ❤️ usando Flask e Python**

