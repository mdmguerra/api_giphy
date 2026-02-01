"""
=============================================================================
SERVICIO DE GIPHY (STICKERS)
=============================================================================

Orquesta las llamadas al cliente GIPHY y mapea las respuestas crudas
a DTOs estructurados (StickersResponseDTO).

=============================================================================
"""

import httpx
from clients.giphyClient import GiphyClient
from DTOs.giphyDtos import (
    StickersResponseDTO,
    StickerItemDTO,
    StickerImageUrlsDTO,
    PaginationDTO,
)


def _map_sticker_item(item: dict) -> StickerItemDTO:
    """Mapea un ítem crudo de GIPHY (GIF Object) a StickerItemDTO."""
    images = item.get("images") or {}
    fh = images.get("fixed_height") or {}
    ds = images.get("downsized") or {}
    orig = images.get("original") or {}
    return StickerItemDTO(
        id=item.get("id", ""),
        title=item.get("title", ""),
        url=item.get("url", ""),
        embed_url=item.get("embed_url", ""),
        images=StickerImageUrlsDTO(
            preview_url=fh.get("url") or ds.get("url"),
            webp_url=fh.get("webp") or orig.get("webp"),
            mp4_url=fh.get("mp4") or orig.get("mp4"),
            original_url=orig.get("url"),
        ),
    )


def _map_pagination(raw: dict) -> PaginationDTO:
    """Mapea el objeto pagination de GIPHY a PaginationDTO."""
    return PaginationDTO(
        offset=raw.get("offset", 0),
        count=raw.get("count", 0),
        total_count=raw.get("total_count"),
    )


class GiphyService:
    """Servicio para obtener stickers de GIPHY."""

    def __init__(self):
        self.client = GiphyClient()

    async def get_stickers_trending(
        self,
        http_client: httpx.AsyncClient,
        limit: int = 25,
        offset: int = 0,
        rating: str | None = None,
    ) -> StickersResponseDTO:
        raw = await self.client.get_stickers_trending(http_client, limit=limit, offset=offset, rating=rating)
        data = [_map_sticker_item(it) for it in raw.get("data", [])]
        pagination = _map_pagination(raw.get("pagination", {}))
        return StickersResponseDTO(data=data, pagination=pagination)

    async def get_stickers_search(
        self,
        q: str,
        http_client: httpx.AsyncClient,
        limit: int = 25,
        offset: int = 0,
        rating: str | None = None,
        lang: str | None = None,
    ) -> StickersResponseDTO:
        raw = await self.client.get_stickers_search(
            q, http_client, limit=limit, offset=offset, rating=rating, lang=lang
        )
        data = [_map_sticker_item(it) for it in raw.get("data", [])]
        pagination = _map_pagination(raw.get("pagination", {}))
        return StickersResponseDTO(data=data, pagination=pagination)
