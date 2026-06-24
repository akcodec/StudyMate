from pydantic import BaseModel, Field


class PageContent(BaseModel):

    page_number: int

    text: str

    images: list = Field(
        default_factory=list
    )


class EnhancedChunk(BaseModel):

    original_text: str=""

    needs_explanation: bool = False

    additional_explanation: str = ""

    example: str = ""



class FinalEnhancedNotes(BaseModel):

    chapter_summary: str = ""

    detailed_notes: str = ""

    important_points: list[str] = Field(
        default_factory=list
    )
class RagAnswer(BaseModel):

    answer: str = ""

    source_summary: str = ""