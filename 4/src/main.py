from fastapi import FastAPI, Query

app = FastAPI()

# BEGIN (write your solution here)
@app.get("/filter")
def filter_values(
    min: int = Query(default=0, ge=0),
    max: int = Query(default=100, le=100),
):
    return {
        "min": min,
        "max": max,
    }
# END
