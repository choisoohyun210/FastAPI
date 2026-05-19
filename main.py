from fastapi import FastAPI
from courses import course_router
import uvicorn

app = FastAPI()

@app.get("/") # app에 대한 동작을 미리 넣어둔 정보
async def welcome() -> dict:
  return{
    "msg" : "2022204041 최수현"
  }

app.include_router(course_router)

if __name__ == "__main__":
  uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)