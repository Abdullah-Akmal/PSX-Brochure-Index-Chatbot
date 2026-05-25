from pathlib import Path
import chromadb


BASE_DIR = Path(__file__).resolve().parents[3]

CHROMA_PATH = BASE_DIR / "data" / "chroma"


client = chromadb.PersistentClient(
    path=str(CHROMA_PATH)
)


collection = client.get_or_create_collection(
    name="psx_brochures"
)