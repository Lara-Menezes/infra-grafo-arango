from src.config.connection import get_db

def populate_data():
    db = get_db()

    # SERVIDORES ---------

    db.aql.execute("""
    UPSERT { _key: "srv-app-01" }
    INSERT { _key: "srv-app-01", cpu: 8, ram: "32GB" }
    UPDATE {}
    IN servidores
    """)

    db.aql.execute("""
    UPSERT { _key: "srv-app-02" }
    INSERT { _key: "srv-app-02", cpu: 8, ram: "32GB" }
    UPDATE {}
    IN servidores
    """)

    db.aql.execute("""
    UPSERT { _key: "srv-db-01" }
    INSERT { _key: "srv-db-01", cpu: 16, ram: "64GB" }
    UPDATE {}
    IN servidores
    """)


    # APLICAÇÕES ---------

    db.aql.execute("""
    UPSERT { _key: "erp" }
    INSERT { _key: "erp", critico: true }
    UPDATE {}
    IN aplicacoes
    """)

    db.aql.execute("""
    UPSERT { _key: "crm" }
    INSERT { _key: "crm", critico: false }
    UPDATE {}
    IN aplicacoes
    """)


    # PESSOAS ---------

    db.aql.execute("""
    UPSERT { _key: "joao" }
    INSERT { _key: "joao", cargo: "Analista" }
    UPDATE {}
    IN pessoas
    """)

    db.aql.execute("""
    UPSERT { _key: "maria" }
    INSERT { _key: "maria", cargo: "Gerente" }
    UPDATE {}
    IN pessoas
    """)

    db.aql.execute("""
    UPSERT { _key: "carlos" }
    INSERT { _key: "carlos", cargo: "Dev" }
    UPDATE {}
    IN pessoas
    """)


    # DEPARTAMENTOS ---------

    db.aql.execute("""
    UPSERT { _key: "financeiro" }
    INSERT { _key: "financeiro" }
    UPDATE {}
    IN departamentos
    """)

    db.aql.execute("""
    UPSERT { _key: "ti" }
    INSERT { _key: "ti" }
    UPDATE {}
    IN departamentos
    """)

    # ARESTAS — SERVIDOR -> APLICAÇÃO (HOSPEDA)

    db.aql.execute("""
    UPSERT {
        _from: "servidores/srv-app-01",
        _to: "aplicacoes/erp"
    }
    INSERT {
        _from: "servidores/srv-app-01",
        _to: "aplicacoes/erp"
    }
    UPDATE {}
    IN hospeda
    """)

    db.aql.execute("""
    UPSERT {
        _from: "servidores/srv-app-02",
        _to: "aplicacoes/crm"
    }
    INSERT {
        _from: "servidores/srv-app-02",
        _to: "aplicacoes/crm"
    }
    UPDATE {}
    IN hospeda
    """)

    db.aql.execute("""
    UPSERT {
        _from: "servidores/srv-db-01",
        _to: "aplicacoes/erp"
    }
    INSERT {
        _from: "servidores/srv-db-01",
        _to: "aplicacoes/erp"
    }
    UPDATE {}
    IN hospeda
    """)


    # ARESTAS — PESSOA -> APLICAÇÃO (USA)

    db.aql.execute("""
    UPSERT {
        _from: "pessoas/joao",
        _to: "aplicacoes/erp"
    }
    INSERT {
        _from: "pessoas/joao",
        _to: "aplicacoes/erp"
    }
    UPDATE {}
    IN usa
    """)

    db.aql.execute("""
    UPSERT {
        _from: "pessoas/maria",
        _to: "aplicacoes/crm"
    }
    INSERT {
        _from: "pessoas/maria",
        _to: "aplicacoes/crm"
    }
    UPDATE {}
    IN usa
    """)


    # ARESTAS — PESSOA -> DEPARTAMENTO (PERTENCE_A)
    
    db.aql.execute("""
    UPSERT {
        _from: "pessoas/joao",
        _to: "departamentos/financeiro"
    }
    INSERT {
        _from: "pessoas/joao",
        _to: "departamentos/financeiro"
    }
    UPDATE {}
    IN pertence_a
    """)

    db.aql.execute("""
    UPSERT {
        _from: "pessoas/maria",
        _to: "departamentos/financeiro"
    }
    INSERT {
        _from: "pessoas/maria",
        _to: "departamentos/financeiro"
    }
    UPDATE {}
    IN pertence_a
    """)

    db.aql.execute("""
    UPSERT {
        _from: "pessoas/carlos",
        _to: "departamentos/ti"
    }
    INSERT {
        _from: "pessoas/carlos",
        _to: "departamentos/ti"
    }
    UPDATE {}
    IN pertence_a
    """)

    print("Dados populados com sucesso (UPSERT).")
