from pydantic import BaseModel
from typing import List, Optional

class Timeslot(BaseModel):
    id: int
    day: str
    start: str
    end: str

class Room(BaseModel):
    id: int
    name: str
    capacity: Optional[int]

class Teacher(BaseModel):
    id: int
    name: str
    availability: Optional[str]

class StudentGroup(BaseModel):
    id: int
    year: str
    name: str
    group_name: str
    size: int

class Lesson(BaseModel):
    id: int
    name: str
    teachers: List[int]
    group: int
    sessions: int

class TimetableRequest(BaseModel):
    timeslots: List[Timeslot]
    rooms: List[Room]
    teachers: List[Teacher]
    groups: List[StudentGroup]
    lessons: List[Lesson]

class TimetableEntry(BaseModel):
    lesson_id: int
    course: str
    instance: int
    teacher_id: int
    teacher_name: str
    room_id: int
    room_name: str
    timeslot_id: int
    day: str
    start: str
    end: str
    group_id: int
    group_name: str
