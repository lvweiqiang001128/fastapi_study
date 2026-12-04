from fastapi import FastAPI,Path,Query,HTTPException
from pydantic import BaseModel,Field
from fastapi.responses import HTMLResponse
from fastapi.responses import FileResponse

app = FastAPI()

@app.get("/user/{id}")
async def hello_world(id:int = Path(...,gt=2,lt=4,description="取值只能是3")):
    return {"id":id}

@app.get("/news/{name}")
async def news_name(name:str = Path(...,min_length=2,max_length=10,description="只能是2到10")):
    return {"name":name}

@app.get("/books")
async def get_books(
        kind:str = Query(...,min_length=5,max_length=255),
        price:int = Query(...,gt=50,lt=100)
):
    return {"kind":kind,"price":price}

class Book(BaseModel):
    name: str = Field(...,min_length=1,max_length=10)
    author: str = Field(...,min_length=1,max_length=10)
    polish: str = Field(...,min_length=1,max_length=10)
    price: int = Field(50,gt=30,lt=100)

@app.post("/books")
async def create_book(book:Book):
    return {"name":book.name,"author":book.author,"polish":book.polish,"price":book.price}

@app.get("/html",response_class=HTMLResponse)
async def get_html():
    return "<h1>这是html回复</h1>"


@app.get("/file")
async def get_file():
    path = Path("./test.html")
    return FileResponse(path)

class News(BaseModel):
    name:str
    author:str
    polish:str
    price:int

@app.post("/news/{name}",response_model=News)
async def create_news(news:News):
    return {
        "name":news.name
        ,"author":news.author
        ,"polish":news.polish
        ,"price":news.price
}

@app.get("/stu/{id}")
async def get_stu(id:int):
    id_list=[1,2,3,4,5,6,7,8,9,]
    if id not in id_list:
        raise HTTPException(status_code=404,detail="你访问的id不在范围内")
    return {"id":id}






