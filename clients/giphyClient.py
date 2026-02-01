"""
=============================================================================
CLIENTE HTTP PARA LA API DE GIPHY
=============================================================================

Este módulo contiene la clase GiphyClient que realiza las peticiones HTTP
a la API de GIPHY para stickers (trending y búsqueda).

Documentación oficial: https://developers.giphy.com/docs/api/

=============================================================================
"""

import httpx
from fastapi import HTTPException

from appsettings import AppSettings


class GiphyClient:
    """
    Cliente HTTP para interactuar con la API de GIPHY (stickers).
    """

    def __init__(self):
        if not AppSettings.GIPHY_API_KEY:
            raise HTTPException(
                status_code=500,
                detail="GIPHY_API_KEY no está configurado. "
                       "Configura esta variable en el archivo .env"
            )

    def _build_params(self, limit: int = 25, offset: int = 0, rating: str | None = None, lang: str | None = None) -> dict:
        params = {
            "api_key": AppSettings.GIPHY_API_KEY,
            "limit": limit,
            "offset": offset,
        }
        if rating is not None:
            params["rating"] = rating
        if lang is not None:
            params["lang"] = lang
        return params

    async def get_stickers_trending(
        self,
        http_client: httpx.AsyncClient,
        limit: int = 25,
        offset: int = 0,
        rating: str | None = None,
    ) -> dict:
        """GET /v1/stickers/trending — devuelve el JSON crudo de GIPHY."""
        url = f"{AppSettings.GIPHY_BASE_URL.rstrip('/')}/stickers/trending"
        params = self._build_params(limit=limit, offset=offset, rating=rating)
        response = await http_client.get(
            url,
            params=params,
            timeout=AppSettings.TIMEOUT_SECONDS,
        )
        if response.status_code != 200:
            raise HTTPException(
                status_code=response.status_code,
                detail="Error al obtener stickers en tendencia desde la API de GIPHY",
            )
        return response.json()

    async def get_stickers_search(
        self,
        q: str,
        http_client: httpx.AsyncClient,
        limit: int = 25,
        offset: int = 0,
        rating: str | None = None,
        lang: str | None = None,
    ) -> dict:
        """GET /v1/stickers/search — devuelve el JSON crudo de GIPHY."""
        url = f"{AppSettings.GIPHY_BASE_URL.rstrip('/')}/stickers/search"
        params = self._build_params(limit=limit, offset=offset, rating=rating, lang=lang)
        params["q"] = q
        response = await http_client.get(
            url,
            params=params,
            timeout=AppSettings.TIMEOUT_SECONDS,
        )
        if response.status_code != 200:
            raise HTTPException(
                status_code=response.status_code,
                detail="Error al buscar stickers desde la API de GIPHY",
            )
        return response.json()
