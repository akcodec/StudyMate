from langchain_core.prompts import PromptTemplate


enhance_notes_prompt = PromptTemplate(

    input_variables=["chunk"],

    template="""
You are an expert teacher.

IMPORTANT RULES:

1. Do NOT rewrite the original notes.
2. Preserve the original notes exactly.
3. Add explanation only if needed.
4. Add example only if useful.
5. Add diagram suggestion if applicable.

Original Notes:

{chunk}

Return:

1. original_text
2. additional_explanation
3. example
4. diagram_suggestion

"""
)

combine_notes_prompt = PromptTemplate(

    input_variables=["notes"],

    template="""
You are an expert teacher.

You are given enhanced notes generated from different chunks.

Combine them into one final well-structured note.

Enhanced Notes:

{notes}

IMPORTANT:

You MUST ALWAYS return ALL of the following fields.

Even if no information is available, return empty strings or empty lists.

Return exactly:

chapter_summary: string

detailed_notes: string

important_points: list[string]

examples: list[string]

diagram_suggestions: list[string]

Return:

1. chapter_summary
2. detailed_notes
3. important_points
4. examples
5. diagram_suggestions
"""
)