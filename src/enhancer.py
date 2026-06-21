from src.llm import get_llm
from src.prompts import enhance_notes_prompt
from src.model import EnhancedChunk

llm = get_llm()


def enhance_chunk(chunk: str):

    structured_llm = (
        llm.with_structured_output(
            EnhancedChunk
        )
    )

    chain = (  enhance_notes_prompt | structured_llm )

    response = chain.invoke(
        {
            "chunk": chunk
        }
    )

    return response