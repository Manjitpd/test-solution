from fastapi import FastAPI , Request


app = FastAPI()

@app.post("/average-score")
async def avg_score(request : Request):
    data = await request.json()
    
    if "scrs" not in data or not isinstance(data["scrs",list]):
        return {"error": "Invalid input 'scrs must be a ist of numbers."}

    scrs = data["scrs"]

     for num in scrs:
        if not isinstance(num,int) and not isinstance(num,float):
            return {"error":"All scores must be numbers"}


     total = 0
     for num in scrs:
        total += num

     count = len(scrs)


     if count >0:
        avg = total / count
     else:
        avg = 0

     return {"average":avg}                

