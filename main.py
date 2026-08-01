import os

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

templates = Jinja2Templates(directory=os.path.join(BASE_DIR, "templates"))
app = FastAPI(title="BankingAI Frontend", version="1.0.0")

app.mount("/frontend", StaticFiles(directory=os.path.join(BASE_DIR, "frontend")), name="frontend")
app.mount("/static", StaticFiles(directory=os.path.join(BASE_DIR, "static")), name="static")


def get_backend_url() -> str:
    return os.environ.get("BACKEND_URL", "")


def render_page(request: Request, template_name: str) -> HTMLResponse:
    return templates.TemplateResponse(
        template_name,
        {
            "request": request,
            "backend_url": get_backend_url(),
        },
    )


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return render_page(request, "login.html")


@app.get("/register", response_class=HTMLResponse)
async def register_page(request: Request):
    return render_page(request, "register.html")


@app.get("/dashboard", response_class=HTMLResponse)
async def dashboard_page(request: Request):
    return render_page(request, "dashboard.html")


@app.get("/loan", response_class=HTMLResponse)
async def loan_page(request: Request):
    return render_page(request, "loan.html")


@app.get("/fraud", response_class=HTMLResponse)
async def fraud_page(request: Request):
    return render_page(request, "fraud.html")


@app.get("/chat", response_class=HTMLResponse)
async def chat_page(request: Request):
    return render_page(request, "chat.html")


@app.get("/history", response_class=HTMLResponse)
async def history_page(request: Request):
    return render_page(request, "history.html")


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", host="0.0.0.0", port=8000)
