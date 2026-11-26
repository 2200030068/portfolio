from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse

app = FastAPI()
templates = Jinja2Templates(directory="templates")
app.mount("/static", StaticFiles(directory="static"), name="static")

VALID_THEMES = {"light", "dark"}


def get_theme(request: Request) -> str:
    theme = request.cookies.get("theme", "dark")
    return theme if theme in VALID_THEMES else "dark"   # ignore tampered cookies


@app.get("/")
def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="home.html",
        context={"theme": get_theme(request)},
    )


@app.get("/change-theme/{theme}")
def change_theme(theme: str):
    if theme not in VALID_THEMES:
        theme = "dark"

    response = RedirectResponse(url="/", status_code=303)
    response.set_cookie(
        key="theme",
        value=theme,
        max_age=60 * 60 * 24 * 30,  
        path="/",
        samesite="lax",
    )
    return response