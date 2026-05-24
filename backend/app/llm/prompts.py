def build_prompt(query, contexts):

    context_text = "\n\n".join(contexts)

    prompt = f"""
You are a financial index assistant.

Answer ONLY from the provided context.

If the answer is unavailable in the context,
say:
'I could not find this in the uploaded brochures.'

Always provide concise and factual answers.

CONTEXT:
{context_text}

QUESTION:
{query}
"""

    return prompt