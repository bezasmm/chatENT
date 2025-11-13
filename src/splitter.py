from langchain_text_splitters import RecursiveCharacterTextSplitter

def splitter(docs : list, chunk_size : int, chunk_overlap : int):
    """
    Splits the documents into chunks, depending on paragraphs, sections, subsections and chapters.
    """
    separators = ["\n \n ", "Section ", "Sous-section ", "Chapitre "]
    text_splitter = RecursiveCharacterTextSplitter(separators=separators, chunk_size=chunk_size, chunk_overlap=chunk_overlap)
    split = text_splitter.split_documents(docs)
    return split
