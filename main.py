import os
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

app = FastAPI(title="Plate Empire", version="0.1.0")
os.makedirs("static", exist_ok=True)
app.mount("/static", StaticFiles(directory="static"), name="static")

BANNERS = [
    {"tag":"ОТКРЫТИЕ","title":"Новая эра охоты за номерами","text":"Собирай редкие комбинации, следи за рынком и создавай собственную коллекцию.","tone":"gold"},
    {"tag":"РЫНОК","title":"Каждый номер имеет свою цену","text":"Обычные, редкие и коллекционные знаки. Успей заметить выгодное предложение.","tone":"blue"},
    {"tag":"СООБЩЕСТВО","title":"Твоя история начинается здесь","text":"Скоро: события, рейтинги игроков и новые способы пополнить гараж.","tone":"violet"}
]
PROMOS = {"PESTART": {"reward": 1000, "label": "Стартовый бонус"}, "GARAGE": {"reward": 500, "label": "Бонус коллекционера"}}

class PromoRequest(BaseModel):
    code: str

@app.get("/")
def index():
    return FileResponse("static/index.html")

@app.get("/health")
def health():
    return {"status": "ok", "game": "Plate Empire"}

@app.get("/api/landing")
def landing():
    return {
        "title": "Plate Empire",
        "subtitle": "Искусство находить редкое",
        "banners": BANNERS,
        "developer_contact": os.getenv("DEVELOPER_CONTACT_URL", ""),
        "version": "0.1.0"
    }

@app.post("/api/promo/redeem")
def redeem_promo(payload: PromoRequest):
    code = payload.code.strip().upper()
    promo = PROMOS.get(code)
    if not promo:
        raise HTTPException(status_code=404, detail="Такого промокода нет или срок его действия закончился.")
    return {"ok": True, "code": code, "reward": promo["reward"], "label": promo["label"],
            "message": "Промокод принят. Бонус будет начислен игровому профилю после его подключения."}
