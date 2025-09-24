import datetime

def to_time(obj):
    if isinstance(obj, datetime.time):
        return obj
    if isinstance(obj, str):
        for fmt in ("%H:%M:%S", "%H:%M"):
            try:
                return datetime.datetime.strptime(obj.strip(), fmt).time()
            except:
                pass
    try:
        return datetime.time(int(obj), 0)
    except:
        return None
