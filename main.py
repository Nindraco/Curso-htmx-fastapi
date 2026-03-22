from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
import uvicorn

app = FastAPI()

# Configuración de plantillas
templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    """Renderiza la página inicial."""
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/get-info", response_class=HTMLResponse)
async def get_info(request: Request):
    """Endpoint que devuelve solo un fragmento de HTML."""
    return templates.TemplateResponse("partials/info.html", {"request": request})

@app.get("/saludo", response_class=HTMLResponse)
async def get_saludo(request: Request, nombre: str):
    """Endpoint que devuelve un saludo personalizado."""
    return templates.TemplateResponse("partials/saludo.html", {"request": request, "nombre": nombre})

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)