import httpx
from fastapi import APIRouter, Query

from services.giphyServices import GiphyService
from DTOs.giphyDtos import StickersResponseDTO

router = APIRouter(prefix="/api")


@router.get("/giphy/stickers/trending", response_model=StickersResponseDTO)
async def get_stickers_trending(
    limit: int = Query(25, ge=1, le=50, description="Número máximo de stickers"),
    offset: int = Query(0, ge=0, description="Desplazamiento en la paginación"),
    rating: str | None = Query(None, description="Filtro de rating: g, pg, pg-13, r"),
):
    async with httpx.AsyncClient() as http_client:
        service = GiphyService()
        return await service.get_stickers_trending(http_client, limit=limit, offset=offset, rating=rating)


@router.get("/giphy/stickers/search", response_model=StickersResponseDTO)
async def get_stickers_search(
    q: str = Query(..., min_length=1, description="Término de búsqueda"),
    limit: int = Query(25, ge=1, le=50, description="Número máximo de stickers"),
    offset: int = Query(0, ge=0, description="Desplazamiento en la paginación"),
    rating: str | None = Query(None, description="Filtro de rating: g, pg, pg-13, r"),
    lang: str | None = Query(None, description="Código de idioma ISO 639-1 (ej: es, en)"),
):
    async with httpx.AsyncClient() as http_client:
        service = GiphyService()
        return await service.get_stickers_search(q, http_client, limit=limit, offset=offset, rating=rating, lang=lang)
