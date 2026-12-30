from fastapi import FastAPI
from pydantic import BaseModel


app = FastAPI()


class Form(BaseModel):
    id:int
    name:str
    isTrue:bool


@app.get("/", status_code=200)
def totalfunction():
    return {
        "Message":"Hello Haaris welcome to fast api server"
    }


@app.post("/post-check", status_code=201)
def post_function(form: Form):
    return{
        "message":"201 form Posted successfully",
        "data":form
    }



