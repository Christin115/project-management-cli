import json
from pathlib import Path
from models.user import User
DB=Path("data/database.json")
def load():
    if not DB.exists(): return []
    data=json.loads(DB.read_text())
    return [User.from_dict(u) for u in data.get("users",[])]
def save(users):
    DB.parent.mkdir(exist_ok=True)
    DB.write_text(json.dumps({"users":[u.to_dict() for u in users]},indent=2))
