from src.llm import get_llm
from src.prompts import enhance_notes_prompt
from src.model import EnhancedChunk

from src.logger import logger
from src.exceptions import LLMResponseError


llm = get_llm()


def invoke_chain(prompt, output_model,input_data):

    try:

        logger.info(
            "LLM enhancement started"
        )

        structured_llm = (
            llm.with_structured_output(
                output_model
            )
        )

        chain = (
            prompt|structured_llm
        )

        max_retries = 3

        for attempt in range(
                max_retries):

            try:

                response = chain.invoke(
                    input_data
                )

                logger.info(
                    "LLM enhancement completed"
                )

                return response

            except Exception as e:

                logger.error(
                    f"Attempt {attempt+1} failed: {e}"
                )

        raise LLMResponseError(
            "Unable to generate response after 3 retries."
        )

    except Exception as e:

        logger.error(
            f"LLM Error: {e}"
        )

        raise LLMResponseError(
            "Unable to enhance notes."
        ) from e


def enhance_chunk(chunk):

    return invoke_chain(

        prompt=enhance_notes_prompt,

        output_model=EnhancedChunk,

        input_data={

            "chunk": chunk

        }

    )