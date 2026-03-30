# Projeto Django Aprendizado 🚀

Este é um projeto desenvolvido para fins de prática, focado na criação de uma API robusta utilizando **Django** e **Django REST Framework (DRF)**. O projeto implementa um sistema simples de gerenciamento de produtos com autenticação JWT, filtragem avançada e documentação automática.

---

## 🛠️ Tecnologias Utilizadas

- **Python 3.10+**
- **Django**: Framework web principal.
- **Django REST Framework (DRF)**: Para construção da API.
- **Simple JWT**: Autenticação baseada em tokens JSON Web Token.
- **Django Filter**: Para buscas e filtragens personalizadas.
- **DRF Spectacular**: Para geração automática da documentação OpenAPI 3.
- **SQLite**: Banco de dados padrão para desenvolvimento.

---

## 🧰 Funcionalidades

- ✅ **CRUD de Produtos**: Criação, listagem, atualização e exclusão de produtos.
- 🔐 **Autenticação JWT**: Proteção de rotas com tokens de acesso e de atualização.
- 🔍 **Filtro e Busca**: Possibilidade de filtrar produtos por nome, preço e ordenar os resultados.
- 📄 **Documentação Interativa**: Swagger UI e Redoc disponíveis nativamente.

---

## 🛠️ Como Instalar e Rodar o Projeto

Siga os passos abaixo para configurar o ambiente em sua máquina local:

### 1. Clonar o repositório
```bash
git clone <url-do-repositorio>
cd projeto-django-aprendizado
```

### 2. Criar e ativar o ambiente virtual (venv)
No Windows:
```bash
python -m venv venv
.\venv\Scripts\activate
```

No Linux/macOS:
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalar as dependências
```bash
pip install -r requirements.txt
```

### 4. Executar as migrações
```bash
python manage.py migrate
```

### 5. Criar um superusuário (Opcional - para acessar o /admin)
```bash
python manage.py createsuperuser
```

### 6. Iniciar o servidor
```bash
python manage.py runserver
```
O servidor estará disponível em [http://127.0.0.1:8000](http://127.0.0.1:8000).

---

## 📌 Principais Endpoints

| Método | Endpoint | Descrição |
| :--- | :--- | :--- |
| **POST** | `/api/token/` | Login e obtenção do token JWT |
| **POST** | `/api/token/refresh/` | Renovação do token JWT |
| **GET** | `/api/products/` | Listagem de produtos (requer login) |
| **POST** | `/api/products/` | Criação de um novo produto (requer login) |
| **GET** | `/docs/` | Documentação interativa Swagger |
| **GET** | `/redoc/` | Documentação alternativa Redoc |

---

## 📖 Documentação da API

A documentação completa da API (Swagger UI) pode ser visualizada acessando a rota `/docs/` com o servidor em execução. Lá você encontrará detalhes de cada endpoint, parâmetros aceitos e exemplos de resposta.

---

## 📝 Licença

Este projeto é livre para fins de estudo e prática.
