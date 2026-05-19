from fastapi import APIRouter
from model import Course
import json

course_router = APIRouter()

@course_router.get("/courses")
async def retrieve_courses():
  with open("courses.json", "r", encoding="utf-8") as f:
      data = json.load(f)

  return data

@course_router.post("/courses")
async def add_course(course: Course) -> dict:
  with open("courses.json", "r", encoding="utf-8") as f:
    data = json.load(f)

  data.append(course.dict())

  with open("courses.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

  return {
    "msg" : "강의 추가 완료",
  }

