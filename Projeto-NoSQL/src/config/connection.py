from arango import ArangoClient

def get_db():
    client = ArangoClient(hosts="http://localhost:8529")

    # Conectar ao database padrão do Arango
    sys_db = client.db(
        "_system",
        username="root",
        password="password"
    )

    # Listar databases disponíveis
    databases = sys_db.databases()

    # Criar database "cmdb" caso não exista
    if "cmdb" not in databases:
        sys_db.create_database(
            "cmdb",
            users=[{
                "username": "root",
                "password": "password"
            }]
        )
        print("Database 'cmdb' criado automaticamente.")

    # Agora conecta no database cmdb
    db = client.db(
        name="cmdb",
        username="root",
        password="password"
    )

    return db
