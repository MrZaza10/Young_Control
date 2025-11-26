from firebase_admin import db
from typing import Union
from fastapi import FastAPI
from config.db import config

# configura o banco
config()

# modelos
from models.triboModel import RequestPostTribo, RequestPutTribo

from models.jovensModel import RequestPostJovem, RequestPutJovem

from models.usuariosModel import RequestPostUsuario, RequestPutUsuario

# controller
from controllers.triboController import TriboController
tribo = TriboController

from controllers.jovemController import JovemController
jovem = JovemController

from controllers.usuarioController import UsuarioController
usuario = UsuarioController

from controllers.rankingController import RankingController
ranking = RankingController

# fastapi
app = FastAPI()

# views
# rotas raiz
@app.get("/")
def raiz():
    return {"messagem": "Servidor está funcionando"}

# get post put delete

# GET
@app.get("/api/tribos")
def pegarTribos():
    return tribo.ler()

@app.get("/api/tribos/{id}")
def pegarTriboPorId(id: str):
    return tribo.lerPorId(id)

# POST
@app.post("/api/tribos")
def colocarTribo(corpoTribo: RequestPostTribo):
    return tribo.criar(corpoTribo)

# PUT /api/tribos/
@app.put("/api/tribos/{id}")
def atualizarTribo(id: str, corpoTribo: RequestPutTribo):
    return tribo.atualizar(id, corpoTribo)

# DELETE
@app.delete("/api/tribos/{id}")
def deletarTribo(id: str):
    return tribo.deletar(id)

# --------------------------------------------------
# rotas jovens

# GET
@app.get("/api/jovens")
def pegarJovens():
    return jovem.ler()

@app.get("/api/jovens/{id}")
def pegarJovensPorId(id: str):
    return jovem.lerPorId(id)

# POST
@app.post("/api/jovens")
def colocarJovens(corpoJovens: RequestPostJovem):
    return jovem.criar(corpoJovens)

# PUT /api/tribos/
@app.put("/api/jovens/{id}")
def atualizarJovens(id: str, corpoJovens: RequestPutJovem):
    return jovem.atualizar(id, corpoJovens)

# DELETE
@app.delete("/api/jovens/{id}")
def deletarJovens(id: str):
    return jovem.deletar(id)

# --------------------------------------------------
# rotas usuarios

# GET
@app.get("/api/usuarios")
def pegarUsuarios():
    return usuario.ler()

@app.get("/api/usuarios/{id}")
def pegarUsuariosPorId(id: str):
    return usuario.lerPorId(id)

# POST
@app.post("/api/usuarios")
def colocarUsuarios(corpoUsuarios: RequestPostUsuario):
    return usuario.criar(corpoUsuarios)

# PUT /api/usuarios
@app.put("/api/usuarios/{id}")
def atualizarUsuarios(id: str, corpoUsuarios: RequestPutUsuario):
    return usuario.atualizar(id, corpoUsuarios)

# DELETE
@app.delete("/api/usuarios/{id}")
def deletarUsuarios(id: str):
    return usuario.deletar(id)

# --------------------------------------------------
# rotas ranking

# GET
@app.get("/api/ranking/{id}")
def lerRankingPorSemana(id: str):
    return ranking.lerPorSemana(id)