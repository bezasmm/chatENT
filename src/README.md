# SRC

The folder 'src' is where the subparts of the Main code are being stocked.

## Loader.py

The code 'Loader.py' takes, so far, a pdf (readable text) as entry for the function 'load_pdf_langchain' (inside the code) and returns a text file allocated in the variable 'documents'.

It requires: 
1. pip install langchain pypdf
2. Path from the library pathlib
3. PyPDFLoader from langchain_community.document_loaders

The function 'load_pdf_langchain' creates an instance of the PyPDFLoader class (by LangChain) passing the file path that we want to process. PyPDFLoader sets up internal structures so when we right after call '.load()' it can process the PDF. The '.load()' method assembles the processed text into 'Documents', a way that LangChain stores text data (and metadata).

Must pass these command lines:

sudo apt-get update
sudo apt-get install -y tesseract-ocr poppler-utils

pip install pytesseract pdf2image
