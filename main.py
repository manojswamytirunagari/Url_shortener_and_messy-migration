from fastapi import FastAPI
from messy_migration.app.routes import router as messy_router
from url_shortener.app.routes import router as shortener_router

app = FastAPI(title="Combined Assignment API")

# Prefixes to separate both apps
app.include_router(messy_router, prefix="/messy")
app.include_router(shortener_router, prefix="/short")
