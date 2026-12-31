from fastapi import FastAPI

app = FastAPI()

# BEGIN (write your solution here)
@app.get("/square")
def get_square(number: int | None = None):
    if number is None:
        return {
            "number": None,
            "square": None,
        }

    return {
        "number": number,
        "square": number ** 2,
    }
# END
