from src.llm import get_llm
from src.prompts import enhance_notes_prompt
from src.model import EnhancedChunk

from src.logger import logger
from src.exceptions import LLMResponseError


llm = get_llm()


def invoke_chain(prompt, output_model, input_data):

    logger.info(
        "LLM enhancement started"
    )

    structured_llm = (
        llm.with_structured_output(
            output_model
        )
    )

    chain = (
        prompt | structured_llm
    )

    response = chain.invoke(
        input_data
    )

    logger.info(
        "LLM enhancement completed"
    )

    return response


def enhance_chunk(chunk):

    return invoke_chain(

        prompt=enhance_notes_prompt,

        output_model=EnhancedChunk,

        input_data={

            "chunk": chunk

        }

    )