import random
from datetime import datetime, timedelta
random.seed(42)
depts = ["Computer Science", "Mathematics", "Physics", "Chemistry", "Biology"]
types = ["check-in", "open-course", "library-entry"]
base = datetime(2026, 11, 10, 7, 30)
with open("data/campus_events_large.csv", "w") as f:
    f.write("event_id,student_id,event_type,department,event_time\n")
    for i in range(1, 20001):
        t = base + timedelta(seconds=random.randint(0, 4 * 3600))
        et = random.choices(types, [6, 3, 1])[0]
        f.write(f"{i},S{random.randint(100,999)},{et},{random.choice(depts)},{t.strftime('%Y-%m-%dT%H:%M:%SZ')}\n")
