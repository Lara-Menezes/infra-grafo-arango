from src.database.graph import create_graph
from src.database.insert_data import populate_data

from src.api.server import app
import uvicorn

if __name__ == "__main__":
    create_graph()
    populate_data()

    uvicorn.run(app, host="0.0.0.0", port=8000)
