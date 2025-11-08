from fastapi import FastAPI, Response, Path, Query, status
from fastapi.responses import HTMLResponse, JSONResponse, PlainTextResponse, FileResponse, RedirectResponse
from fastapi.encoders import jsonable_encoder
from fastapi.staticfiles import StaticFiles

app=FastAPI()

#       Класс FastAPI и обработка запроса и  отправка ответа

@app.get('/')
def read_root():
    html_content="<h2>Hello METANIT.COM!</h2>"
    return HTMLResponse(html_content)

@app.get('/root')
def root():
    return {'message':'something'}

@app.get("/json")
def root_json():
    data = {"message": "Hello METANIT.COM"}
    json_data = jsonable_encoder(data)
    return JSONResponse(content=json_data)

@app.get("/response")
def response():
    data = "Hello METANIT.COM"
    return Response(content=data, media_type="text/plain")

@app.get("/plain")
def plain():
    data = "Hello METANIT"
    return PlainTextResponse(content=data)

@app.get("/html", response_class = HTMLResponse)
def root_html():
    return "<h2>Hello METANIT.COM</h2>"

#               Отправка файлов с сервера

@app.get("/file")
def rootfile():
    return FileResponse("public/index.html")

@app.get("/file2")
def rootfile2():
    return FileResponse("public/index.html", 
                        filename="mainpage.html", 
                        media_type="application/octet-stream")

#                    Параметры пути
# @app.get("/users/{id}")
# def users(id):
#     return {"user_id": id}

@app.get("/users/{name}/{age}")
def users2(name, age):
    return {"user_name": name, "user_age": age}

@app.get("/users/{name}-{age}")
def users3(name, age):
    return {"user_name": name, "user_age": age}

# @app.get("/user/{id}")
# def user(id: int):
#     return {"user_id": id}


@app.get("/user/{name}/{age}")
def user(name:str  = Path(), 
            age: int = Path(ge=18, lt=111)):
    return {"name": name, "age": age}

@app.get("/users/{phone}")
def users(phone:str  = Path(pattern=r"^\d{11}$")):
    return {"phone": phone}

#               Параметры строки запроса

# @app.get("/querystring")
# def get_model(name, age):
#     return {"user_name": name, "user_age": age}

# @app.get("/querystring")
# def get_model(name = "Undefined", age = 18):
#     return {"user_name": name, "user_age": age}

# @app.get("/querystring")
# def get_model(name: str = "Undefined", age: int = 18):
#     return {"user_name": name, "user_age": age}

@app.get("/querystring")
def querystring(name:str  = Query(min_length=3, max_length=20), 
            age: int  = Query(ge=18, lt=111)):
    return {"name": name, "age": age}

# @app.get("/querystring")
# def querystring(phone:str  = Query(pattern=r"^\d{11}$")):
#     return {"phone": phone}

@app.get("/querystringname")
def querystringname(name: str = Query(default="Undefined", min_length=2)):
    return {"name": name}

@app.get("/people/querylist")
def querylist(people: list[str]  = Query()):
    return {"people": people}

@app.get("/peoples/{name}")
def users(name:str  = Path(min_length=3, max_length=20), 
            age: int = Query(ge=18, lt=111)):
    return {"name": name, "age": age}

#                  Отправка статусных кодов

@app.get("/notfound", status_code=404)
def notfound():
    return  {"message": "Resource Not Found"}

@app.get("/notfound1", status_code=status.HTTP_404_NOT_FOUND)
def notfound1():
    return  {"message": "Resource Not Found1"}

@app.get("/notfound2")
def notfound2():
    return JSONResponse(content={"message": "Resource Not Found2"}, status_code=404)

@app.get("/acc/{id}", status_code=200)
def accStatus(response: Response, id: int = Path()):
    if id < 1:
        response.status_code = 400
        return {"message": "Incorrect Data"}
    return  {"message": f"Id = {id}"}

#               Переадресация

# @app.get("/old")
# def old():
#     return RedirectResponse("/new")
 
@app.get("/new")
def new():
    return PlainTextResponse("Новая страница")

# @app.get("/old", response_class= RedirectResponse)
# def old():
#     return "/new"

@app.get("/old1")
def old1():
    return RedirectResponse("https://metanit.com/python/fastapi")

@app.get("/old")
def old():
    return RedirectResponse("/new", status_code=302)

#               Статические файлы

app.mount("/static", StaticFiles(directory="public", html=True))