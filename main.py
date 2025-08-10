
from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from saju_logic import analyze_saju

app = FastAPI()

templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
async def form_page(request: Request):
    return templates.TemplateResponse("form.html", {"request": request})

@app.post("/result", response_class=HTMLResponse)
async def result_page(request: Request, name: str = Form(...), birth: str = Form(...), time: str = Form(...), gender: str = Form(...)):
    analysis = analyze_saju(name, birth, time, gender)
    return templates.TemplateResponse("result.html", {"request": request, "name": name, "analysis": analysis})
