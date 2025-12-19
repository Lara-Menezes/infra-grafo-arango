from src.config.connection import get_db

def impacto_falha(servidor_key: str):
    db = get_db()

    query = """
    FOR v, e, p IN 1..5 OUTBOUND @srv GRAPH "infra_graph"
        RETURN DISTINCT v
    """

    result = db.aql.execute(
        query,
        bind_vars={"srv": f"servidores/{servidor_key}"}
    )

    return [doc for doc in result]
