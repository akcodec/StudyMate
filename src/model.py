from pydantic import BaseModel, Field


class PageContent(BaseModel):

    page_number: int

    text: str

    images: list = Field(
        default_factory=list
    )


class EnhancedChunk(BaseModel):

    original_text: str

    additional_explanation: str = ""

    example: str = ""

    diagram_suggestion: str = ""