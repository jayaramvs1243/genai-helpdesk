from enum import Enum
from pydantic import BaseModel, Field


class SourceType(str, Enum):
    """Enumeration for the source of the knowledge document."""
    MANUAL = "manual"
    FAQ = "faq"
    TICKET = "ticket"


class DocumentMetadata(BaseModel):
    """
    Pydantic model for the metadata of a document to be stored in ChromaDB.
    This enforces the unified schema for all ingested sources.
    """
    module_id: str = Field(
        ...,
        description="The functional application module (e.g., 'Treasury', 'Payroll')."
    )
    source_type: SourceType = Field(
        ...,
        description="The origin of the document (e.g., 'manual', 'faq', 'ticket')."
    )
    reference_id: str = Field(
        ...,
        description="A unique tracking string for debugging (e.g., 'User_Manual_v2.pdf#Page4' or 'TKT-10293')."
    )

    def to_dict(self) -> dict:
        """Converts the Pydantic model to a dictionary suitable for ChromaDB metadata."""
        return self.model_dump()