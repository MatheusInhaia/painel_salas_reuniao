# 📊 Painel de Salas de Reunião

## 📌 Sobre o Projeto

Este projeto foi desenvolvido como uma iniciativa pessoal com foco em portfólio, mas também aplicado em um cenário real de negócio.

A solução surgiu da necessidade de disponibilizar, em tempo real, a visualização da ocupação das salas de reunião, principalmente na recepção da empresa, facilitando a gestão e utilização dos espaços.

---

## 🚀 Funcionalidades

* Visualização em tempo real da ocupação das salas
* Interface interativa baseada em calendário
* Integração com agenda corporativa (Microsoft 365)
* Organização modular do código (callbacks, components, services)

---

## 🔗 Integrações

O projeto realiza integração com a API da Microsoft através do Microsoft Graph API, permitindo o acesso às agendas das salas de reunião.

Autenticação realizada via Azure AD utilizando:

* Authority (Tenant)
* Escopo (`https://graph.microsoft.com/.default`)

---

## 🛠️ Tecnologias utilizadas

* Python
* Pandas
* Dash (Plotly)
* Dash FullCalendar
* Microsoft Graph API

---

## 📂 Estrutura do Projeto

```id="8l7v1c"
dashboard_salas_reuniao/
│
├── assets/           # Estilos e imagens
├── callbacks/        # Lógica do Dash
├── components/       # Layout e UI
├── services/         # Integrações e regras de negócio
├── core/             # Autenticação e configurações
├── data/             # Camada de dados
├── app.py            # Aplicação principal
└── requirements.txt  # Dependências
```

---

## ▶️ Como rodar o projeto

### 1. Clonar o repositório

```id="lq0xtv"
git clone https://github.com/seu-usuario/seu-repo.git
```

### 2. Criar ambiente virtual

```id="o3y9te"
python -m venv venv
```

### 3. Ativar ambiente

```id="6g9m1k"
venv\Scripts\activate
```

### 4. Instalar dependências

```id="2zt3v7"
pip install -r requirements.txt
```

### 5. Configurar variáveis de ambiente

As credenciais da aplicação são configuradas diretamente nas variáveis de ambiente do sistema operacional.

Exemplo no Windows (PowerShell):

```bash
setx TENANT_ID "seu-tenant-id"
setx CLIENT_ID "seu-client-id"
setx CLIENT_SECRET "seu-client-secret"
```

Após configurar, reinicie o terminal para aplicar as variáveis.

---


---

### 6. Executar aplicação

```id="9mt2y6"
python app.py
```

---

## 📸 Demonstração


<img width="1920" height="1046" alt="painel" src="https://github.com/user-attachments/assets/b79addb0-31b1-4631-aa01-aae616753d6c" />

---

## 🎯 Objetivo

Este projeto demonstra habilidades em:

* Integração com APIs corporativas
* Autenticação com Azure AD
* Estruturação de aplicações modulares
* Aplicação prática em cenário real

---


## 👨‍💻 Autor

Matheus Inhaia

