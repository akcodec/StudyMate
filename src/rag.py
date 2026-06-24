from src.enhancer import invoke_chain
from src.prompts import rag_prompt
from src.model import RagAnswer


def answer_question(
        question,
        context
):

    return invoke_chain(

        prompt=rag_prompt,

        output_model=RagAnswer,

        input_data={

            "question": question,

            "context": context

        }

    )