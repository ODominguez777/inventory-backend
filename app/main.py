from fastapi import FastAPI
from app.core.config import settings

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    docs_url='/api/docs',
    redoc_url='/api/redoc',
)


@app.get('/health')
def health():
    return {'status': 'ok', 'version': settings.VERSION}
