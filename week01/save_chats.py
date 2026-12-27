import json
from pathlib import Path
from pip_bot import answer

questions = ["Can I get a refund?", "I want my money back", "A është falas?"]
records = [{"question":q, "answer": answer(q)} for q in questions]

path = Path(__file__).parent / "chats.json"
path.write_text(json.dumps(records, indent=2, ensure_ascii=False) ,
                encoding="utf-8") 
loaded = json.loads(path.read_text(encoding="utf-8"))
print("saved and loaded", len(loaded), "records")
print(loaded[-1])