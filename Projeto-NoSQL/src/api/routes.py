from fastapi import APIRouter, HTTPException
from src.database.crud_aql import *
from src.database.queries import impacto_falha

router = APIRouter()

# ======================
# SERVIDORES
# ======================

@router.post("/servidores")
def create_servidor_api(data: dict):
    return create_servidor(data)

@router.get("/servidores")
def list_servidores_api():
    return list_servidores()

@router.put("/servidores/{key}")
def update_servidor_api(key: str, data: dict):
    return update_servidor(key, data)

@router.delete("/servidores/{key}")
def delete_servidor_api(key: str):
    return delete_servidor(key)

# ======================
# APLICAÇÕES
# ======================

@router.post("/aplicacoes")
def create_aplicacao_api(data: dict):
    return create_aplicacao(data)

@router.get("/aplicacoes")
def list_aplicacoes_api():
    return list_aplicacoes()

@router.put("/aplicacoes/{key}")
def update_aplicacao_api(key: str, data: dict):
    return update_aplicacao(key, data)

@router.delete("/aplicacoes/{key}")
def delete_aplicacao_api(key: str):
    return delete_aplicacao(key)

# ======================
# PESSOAS
# ======================

@router.post("/pessoas")
def create_pessoa_api(data: dict):
    return create_pessoa(data)

@router.get("/pessoas")
def list_pessoas_api():
    return list_pessoas()

@router.put("/pessoas/{key}")
def update_pessoa_api(key: str, data: dict):
    return update_pessoa(key, data)

@router.delete("/pessoas/{key}")
def delete_pessoa_api(key: str):
    return delete_pessoa(key)

# ======================
# Impacto
# ======================

@router.get("/impacto/{servidor}")
def get_impacto(servidor: str):
    return impacto_falha(servidor)
