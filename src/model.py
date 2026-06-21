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

class FinalEnhancedNotes(BaseModel):

    chapter_summary: str = ""

    detailed_notes: str = ""

    important_points: list[str] = Field(
        default_factory=list
    )

    examples: list[str] = Field(
        default_factory=list
    )

    diagram_suggestions: list[str] = Field(
        default_factory=list
    )