from tinydb import TinyDB

TABLES = ("config", "products", "stations", "raw_batches", "orders")

def load_master_data(db_path: str) -> dict[str, list[dict]]:
    with TinyDB(db_path, access_mode="r", encoding="utf-8") as db:
        return {name: [dict(row) for row in db.table(name).all()]
                for name in TABLES}