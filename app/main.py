from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"Hello": "World"}

# Intentional syntax error below to break the app
goo_goo_ga_ga =