# CodeLeap Network API

Uma API REST desenvolvida em Django para gerenciar posts em uma rede social chamada CodeLeap Network. A aplicação permite criar, visualizar, editar e excluir posts, além de contar com uma interface de modal de boas-vindas para entrada de usuários.

## 🚀 Funcionalidades

### 📝 Gerenciamento de Posts
- **Listar Posts**: Visualizar todos os posts ordenados por data de criação (mais recentes primeiro)
- **Criar Post**: Criar novos posts com título, conteúdo e username
- **Visualizar Post**: Ver detalhes específicos de um post
- **Editar Post**: Atualizar título e conteúdo de posts existentes
- **Excluir Post**: Remover posts da rede

### 👤 Interface de Usuário
- **Modal de Boas-vindas**: Interface modal para entrada de usuários na rede
- **Validação de Username**: Sistema para captura e validação de nomes de usuário

## 🛠️ Tecnologias Utilizadas

- **Backend**: Django 5.2.6
- **API**: Django REST Framework
- **Banco de Dados**: SQLite (padrão)
- **Frontend**: Bootstrap 5.3.0, JavaScript
- **CORS**: django-cors-headers para integração com frontend React

## 📊 Estrutura do Projeto

```
codeleap/
├── careers/          # App principal para gerenciar posts
├── home_modal/       # App para interface de modal
├── templates/        # Templates HTML
├── settings.py       # Configurações do Django
├── urls.py          # URLs principais
└── db.sqlite3       # Banco de dados SQLite
```

## 🔗 Endpoints da API

### Posts Management

| Método | Endpoint | Descrição | Parâmetros |
|--------|----------|-----------|------------|
| `GET` | `/careers/` | Lista todos os posts | - |
| `POST` | `/careers/` | Cria um novo post | `username`, `title`, `content` |
| `GET` | `/careers/{id}/` | Busca post específico | `id` (path parameter) |
| `PUT` | `/careers/{id}/` | Atualiza post completo | `title`, `content` |
| `PATCH` | `/careers/{id}/` | Atualiza post parcial | `title` e/ou `content` |
| `DELETE` | `/careers/{id}/` | Exclui post | `id` (path parameter) |

### Interface
| Método | Endpoint | Descrição |
|--------|----------|-----------|
| `GET` | `/modal/` | Página com modal de boas-vindas |

## 📋 Modelo de Dados

### Post Model
```python
{
    "id": int,                    # ID único do post
    "username": str,              # Nome do usuário (máx. 100 chars)
    "title": str,                 # Título do post (máx. 200 chars)
    "content": str,               # Conteúdo do post (texto longo)
    "created_datetime": datetime  # Data/hora de criação (automática)
}
```

## 🔧 Serializers

### PostSerializer (Listagem/Visualização)
- Campos: `id`, `username`, `created_datetime`, `title`, `content`
- Campos somente leitura: `id`, `created_datetime`

### PostCreateSerializer (Criação)
- Campos: `username`, `title`, `content`
- Todos os campos obrigatórios

### PostUpdateSerializer (Edição)
- Campos: `title`, `content`
- Permite atualização parcial ou completa

## 🚦 Exemplos de Uso

### 1. Listar todos os posts
```bash
GET /careers/
```

**Resposta:**
```json
[
    {
        "id": 1,
        "username": "john_doe",
        "created_datetime": "2025-09-06T10:30:00Z",
        "title": "Meu primeiro post",
        "content": "Este é o conteúdo do meu primeiro post na CodeLeap Network!"
    }
]
```

### 2. Criar um novo post
```bash
POST /careers/
Content-Type: application/json

{
    "username": "jane_smith",
    "title": "Aprendendo Django",
    "content": "Hoje estou aprendendo a criar APIs com Django REST Framework."
}
```

### 3. Atualizar um post
```bash
PUT /careers/1/
Content-Type: application/json

{
    "title": "Título Atualizado",
    "content": "Conteúdo atualizado do post."
}
```

### 4. Excluir um post
```bash
DELETE /careers/1/
```

## ⚙️ Configuração e Instalação

### Pré-requisitos
- Python 3.8+
- Django 5.2.6
- Django REST Framework

### Instalação
1. Clone o repositório
2. Instale as dependências:
```bash
pip install django djangorestframework django-cors-headers
```

3. Execute as migrações:
```bash
python manage.py makemigrations
python manage.py migrate
```

4. Inicie o servidor:
```bash
python manage.py runserver
```

## 🔒 Configurações de Segurança

- **Debug Mode**: Habilitado para desenvolvimento (`DEBUG = True`)
- **CORS**: Configurado para aceitar requisições de `http://localhost:3000` (React)
- **CSRF**: Proteção CSRF habilitada
- **Secret Key**: Configurada para desenvolvimento (alterar em produção)

## 🌐 Integração Frontend

A API está configurada para trabalhar com aplicações React através do CORS. O modal de boas-vindas utiliza Bootstrap para interface responsiva e JavaScript para interatividade.

### Modal de Usuário
- Interface modal automática na abertura da página
- Campo de entrada para username (demonstrativa, não possui conexão ativa)
- Validação frontend básica
- Design responsivo com Bootstrap

## 📱 Apps Django

### 1. careers
- **Responsabilidade**: Gerenciamento completo de posts
- **Models**: Post
- **Views**: PostListCreateView, PostDetailView
- **Serializers**: PostSerializer, PostCreateSerializer, PostUpdateSerializer

### 2. home_modal
- **Responsabilidade**: Interface de entrada do usuário
- **Views**: user_modal_view
- **Templates**: Modal de boas-vindas

## 🔄 Ordenação e Filtros

- **Posts ordenados**: Por data de criação decrescente (mais recentes primeiro)
- **Timezone**: UTC configurado
- **Internacionalização**: Inglês americano (en-us)

## 📚 Próximas Melhorias

- [ ] Autenticação e autorização de usuários
- [ ] Paginação para listagem de posts
- [ ] Sistema de curtidas e comentários
- [ ] Upload de imagens nos posts
- [ ] Filtros e busca avançada
- [ ] Notificações em tempo real
- [ ] API de validação de username

## 🤝 Contribuição

Contribuições são bem-vindas! Sinta-se à vontade para abrir issues ou enviar pull requests.

## 📄 Licença

Este projeto está sob licença MIT. Veja o arquivo LICENSE para mais detalhes.