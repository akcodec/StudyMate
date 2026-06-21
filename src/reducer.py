from src.prompts import combine_notes_prompt
from src.model import FinalEnhancedNotes
from src.enhancer import invoke_chain


def combine_notes(enhanced_notes):

    notes_text = ""

    for note in enhanced_notes:

        notes_text += f"""

Original Notes:
{note.original_text}

Explanation:
{note.additional_explanation}

Example:
{note.example}

Diagram:
{note.diagram_suggestion}

"""

    return invoke_chain(

        prompt=combine_notes_prompt,

        output_model=FinalEnhancedNotes,

        input_data={

            "notes": notes_text

        }

    )