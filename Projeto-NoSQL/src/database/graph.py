from src.config.connection import get_db

def create_graph():
    db = get_db()

    vertex_collections = [
        "servidores",
        "aplicacoes",
        "pessoas",
        "departamentos" 
    ]

    edge_collections = [
        "hospeda",
        "usa",
        "pertence_a"
    ]

    # Criar coleções de vértices
    for name in vertex_collections:
        if not db.has_collection(name):
            db.create_collection(name)


    # Criar coleções de arestas
    for name in edge_collections:
        if not db.has_collection(name):
            db.create_collection(name, edge=True)

    # Criar grafo
    if not db.has_graph("infra_graph"):
        graph = db.create_graph("infra_graph")

        graph.create_edge_definition(
            edge_collection="hospeda",
            from_vertex_collections=["servidores"],
            to_vertex_collections=["aplicacoes"]
        )

        graph.create_edge_definition(
            edge_collection="usa",
            from_vertex_collections=["pessoas"],
            to_vertex_collections=["aplicacoes"]
        )

        graph.create_edge_definition(
            edge_collection="pertence_a",
            from_vertex_collections=["pessoas"],
            to_vertex_collections=["departamentos"]
        )

    print("Grafo criado com sucesso!")
