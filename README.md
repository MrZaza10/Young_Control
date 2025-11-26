# Young Control

Sistema de controle de presenças e ranking para o grupo de jovens da igreja. Construído em **Python + FastAPI** utilizando **Firebase Realtime Database** como back-end.

---

## Sobre o Projeto

O **Young Control** foi desenvolvido para organizar o encontro semanal de jovens, registrando:

* Quantos jovens compareceram
* A qual tribo cada jovem pertence
* Pontuação das tribos por presença
* Ranking semanal atualizado automaticamente

O projeto ainda **não possui interface web/app**, mas toda a estrutura do back-end em Python já está pronta para expansão futura.

---

## Estrutura do Projeto

```
YoungControl/
│
├── config/
│   └── db.py
│
├── controllers/
│   ├── jovemController.py
│   ├── rankingController.py
│   ├── triboController.py
│   └── usuarioController.py
│
├── models/
│   ├── jovensModel.py
│   ├── rankingModel.py
│   ├── triboModel.py
│   └── usuariosModel.py
│
├── main.py
└── README.md
```

---

## Tecnologias Utilizadas

* **Python 3**
* **FastAPI** (API REST)
* **Firebase Admin SDK**
* **Firebase Realtime Database**

---

## Configuração do Ambiente

### 1. Instale as dependências

```bash
pip install fastapi uvicorn firebase-admin
```

### 2. Adicione sua chave do Firebase

Coloque o arquivo JSON dentro da raiz do projeto:

```
./chave-firebase.json
```

### 3. Execute a API

```bash
uvicorn main:app --reload
```

A API iniciará em:

```
http://localhost:8000
```

---

## Endpoints Principais

### Jovens

```
GET    /jovens
GET    /jovens/{id}
POST   /jovens
PUT    /jovens/{id}
DELETE /jovens/{id}
```

### Tribos

```
GET    /tribos
GET    /tribos/{id}
POST   /tribos
PUT    /tribos/{id}
DELETE /tribos/{id}
```

### Usuários (Equipe)

```
GET    /usuarios
GET    /usuarios/{id}
POST   /usuarios
PUT    /usuarios/{id}
DELETE /usuarios/{id}
```

### Ranking

```
GET /ranking/{semana}
```

---

## Lógica do Ranking

Sempre que um jovem é registrado via POST:

* Ele ganha +1 ponto para sua tribo
* O ranking da semana é atualizado automaticamente

O arquivo responsável por isso é:

```
models/rankingModel.py
```

---

## Expansões Futuras

* Interface web completa
* Painel administrativo
* App mobile
* QR Code para registro automático de presença
* Autenticação de usuários

---

## Autores

Projeto desenvolvido pela equipe do **Young Control** — Ministério de Jovens.

---

## Licença

Este projeto ainda **não possui licença definida**. Caso deseje torná-lo público, uma licença MIT pode ser adicionada.