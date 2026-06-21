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