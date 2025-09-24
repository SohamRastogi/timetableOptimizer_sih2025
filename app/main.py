from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .models import TimetableRequest, TimetableEntry
from .optimizer import optimize_timetable

app = FastAPI(title="Timetable Optimizer API")

# Enable CORS for your frontend URL
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # replace "*" with your frontend URL for production
    allow_methods=["*"],
    allow_headers=["*"]
)

@app.post("/optimize_timetable", response_model=list[TimetableEntry])
def get_timetable(req: TimetableRequest):
    timetable_df = optimize_timetable(
        timeslots=[t.dict() for t in req.timeslots],
        rooms=[r.dict() for r in req.rooms],
        teachers=[t.dict() for t in req.teachers],
        groups=[g.dict() for g in req.groups],
        lessons=[l.dict() for l in req.lessons]
    )
    # convert DataFrame to list of dicts
    timetable_json = timetable_df.to_dict(orient="records")
    return timetable_json
