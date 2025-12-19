from src.config.connection import get_db

# ======================
# SERVIDORES
# ======================

def create_servidor(data: dict):
    db = get_db()
    query = """
    INSERT @doc INTO servidores
    RETURN NEW
    """
    return list(db.aql.execute(query, bind_vars={"doc": data}))[0]


def list_servidores():
    db = get_db()
    query = "FOR s IN servidores RETURN s"
    return list(db.aql.execute(query))


def update_servidor(key: str, data: dict):
    db = get_db()
    query = """
    UPDATE @key WITH @data IN servidores
    RETURN NEW
    """
    return list(db.aql.execute(
        query,
        bind_vars={"key": key, "data": data}
    ))[0]


def delete_servidor(key: str):
    db = get_db()
    query = "REMOVE @key IN servidores"
    db.aql.execute(query, bind_vars={"key": key})
    return {"message": "Servidor removido"}


# ======================
# APLICAÇÕES
# ======================

def create_aplicacao(data: dict):
    db = get_db()
    query = "INSERT @doc INTO aplicacoes RETURN NEW"
    return list(db.aql.execute(query, bind_vars={"doc": data}))[0]


def list_aplicacoes():
    db = get_db()
    return list(db.aql.execute("FOR a IN aplicacoes RETURN a"))


def update_aplicacao(key: str, data: dict):
    db = get_db()
    query = "UPDATE @key WITH @data IN aplicacoes RETURN NEW"
    return list(db.aql.execute(
        query,
        bind_vars={"key": key, "data": data}
    ))[0]


def delete_aplicacao(key: str):
    db = get_db()
    db.aql.execute("REMOVE @key IN aplicacoes", bind_vars={"key": key})
    return {"message": "Aplicação removida"}


# ======================
# PESSOAS
# ======================

def create_pessoa(data: dict):
    db = get_db()
    return list(db.aql.execute(
        "INSERT @doc INTO pessoas RETURN NEW",
        bind_vars={"doc": data}
    ))[0]


def list_pessoas():
    db = get_db()
    return list(db.aql.execute("FOR p IN pessoas RETURN p"))


def update_pessoa(key: str, data: dict):
    db = get_db()
    query = "UPDATE @key WITH @data IN pessoas RETURN NEW"
    return list(db.aql.execute(
        query,
        bind_vars={"key": key, "data": data}
    ))[0]


def delete_pessoa(key: str):
    db = get_db()
    db.aql.execute("REMOVE @key IN pessoas", bind_vars={"key": key})
    return {"message": "Pessoa removida"}
