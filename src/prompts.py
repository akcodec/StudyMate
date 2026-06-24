from langchain_core.prompts import PromptTemplate


enhance_notes_prompt = PromptTemplate(

    input_variables=["chunk"],

    template="""
You are an expert teacher.

Analyze the notes.

IMPORTANT:

1. Do NOT rewrite the notes.
2. If notes are already easy to understand:
   - needs_explanation = false
   - additional_explanation = ""
   - example = ""

3. If explanation is required:
   - needs_explanation = true
   - provide additional_explanation
   - provide example if useful

Original Notes:

{chunk}

Return:
You MUST ALWAYS return all fields.

1. original_text
2. needs_explanation
3. additional_explanation
4. example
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

IMPORTANT:

Return only 5-10 most important points if content is that much otherwise only 2 to 3 points.

Do NOT include every concept.

Keep points concise.

Maximum 1 sentence per point.

Always return all fields.

Return:
You MUST ALWAYS return all fields.

1. chapter_summary
2. detailed_notes
3. important_points
"""
)

rag_prompt = PromptTemplate(

    input_variables=[

        "context",

        "question"

    ],

    template="""
You are a study assistant.

Answer ONLY using the provided context.

If answer is not available in context,
say:

"I could not find this information in the notes."

Context:

{context}

Question:

{question}

Return:

1. answer
2. source_summary
"""
)