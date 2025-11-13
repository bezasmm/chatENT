from langchain.prompts import PromptTemplate

# A RAG prompt typically consists of:
# A system message explaining the role of the AI.
# A context containing retrieved documents.
# A user question.

def custom():
    """
    The customized RAG prompt.
    """
    Prompt_template = """
    You are a helpful AI assistant for question-answering tasks. Use the following pieces of retrieved context to answer the question.
    If the context does not contain enough information, respond with "Je ne sais pas."
    Context:
    {context}
    Question:
    {question}
    Answer:
    """
    
    # Create a PromptTemplate object
    Custom_prompt = PromptTemplate(
        input_variables=["context", "question"],
        template=Prompt_template,
    )
    return Custom_prompt

