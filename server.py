from fastapi import FastAPI, HTTPException
import uvicorn

app = FastAPI()

RATES = {
    "USD": 1.0,
    "EUR": 0.92,
    "RUB": 90.5,
    "GBP": 0.79,
    "JPY": 150.25,
    "CNY": 7.24
}

@app.get("/currencies")
def get_currencies():
    return {"currencies": list(RATES.keys())}

@app.get("/convert")
def convert(amount: float, from_curr: str, to_curr: str):
    if from_curr not in RATES or to_curr not in RATES:
        raise HTTPException(status_code=400, detail="Неизвестная валюта")
    
    if amount <= 0:
        raise HTTPException(status_code=400, detail="Сумма должна быть больше нуля")
    
    rate = RATES[to_curr] / RATES[from_curr]
    result = amount * rate
    
    return {
        "amount": amount,
        "from": from_curr,
        "to": to_curr,
        "result": round(result, 2),
        "rate": round(rate, 4)
    }

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
