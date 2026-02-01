"""
=============================================================================
DTOs PARA LA API DE GIPHY (STICKERS)
=============================================================================

Define la estructura de las respuestas de stickers (imágenes GIF/WebP) de GIPHY.

=============================================================================
"""

from typing import Optional
from pydantic import BaseModel, Field


# =============================================================================
# STICKERS (GIF Object de GIPHY)
# =============================================================================


class StickerImageUrlsDTO(BaseModel):
    """
    URLs de las distintas calidades de un sticker.
    GIPHY recomienda WEBP para stickers (mejor calidad/tamaño).
    """
    preview_url: Optional[str] = Field(None, description="URL de vista previa (fixed_height o downsized)")
    webp_url: Optional[str] = Field(None, description="URL en formato WebP (recomendado para stickers)")
    mp4_url: Optional[str] = Field(None, description="URL en formato MP4")
    original_url: Optional[str] = Field(None, description="URL del original en alta resolución")


class StickerItemDTO(BaseModel):
    """Un sticker individual con sus URLs de imagen."""
    id: str = Field(..., description="ID único del sticker en GIPHY")
    title: str = Field(..., description="Título del sticker")
    url: str = Field(..., description="URL de la página del sticker en GIPHY")
    embed_url: str = Field(..., description="URL para embeber el sticker")
    images: StickerImageUrlsDTO = Field(..., description="URLs de las distintas calidades de imagen")


class PaginationDTO(BaseModel):
    """Información de paginación de la respuesta GIPHY."""
    offset: int = Field(..., description="Desplazamiento actual en la paginación")
    count: int = Field(..., description="Número de ítems devueltos en esta página")
    total_count: Optional[int] = Field(None, description="Total de ítems disponibles (no en todos los endpoints)")


class StickersResponseDTO(BaseModel):
    """Respuesta de trending o búsqueda de stickers."""
    data: list[StickerItemDTO] = Field(..., description="Lista de stickers")
    pagination: PaginationDTO = Field(..., description="Información de paginación")
