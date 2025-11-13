import os
import pytesseract
from langchain_community.document_loaders import PyPDFLoader
from pdf2image import convert_from_path
from pathlib import Path
import docx
import zipfile
from pptx import Presentation
from langchain.docstore.document import Document
import json

# ====== OBSERVATIONS ======== #
# It is necessary to have both PyTesseract and Poppler in the PATH (apparently not a problem for Linux);

# If tesseract is on PATH, you usually don't need to set this.
# But if needed, it can be used an environment variable as a fallback:
# For example, if not found on PATH, can specify a fallback from env:
""" To use locally """
pytesseract.pytesseract.tesseract_cmd = os.environ.get("TESSERACT_CMD", "tesseract")

# Similarly, if poppler is installed via package manager (poppler-utils),
# `convert_from_path` can find `pdftoppm` automatically.
# If needed, can still define an environment variable like this:
""" To use locally """
POPPLER_PATH = os.environ.get("POPPLER_PATH", None)

# ====== PATH SETUP ======
current_dir = Path(__file__).parent # Points to `prototype2/src`
metadata_file = current_dir.parent / "sample" / "metadata.json"  # Points to `prototype2/sample/metadata.json`
folder_path = current_dir.parent / "sample"

"""
To use on AdminBE:

import easyocr
import fitz

reader = easyocr.Reader(['en','fr'])
if not os.path.isdir("images"):
    os.mkdir("images")
"""

def load_metadata(json_file: str) -> dict:
    """
    Load the metadata JSON file into a Python dictionary.
    """
    with open(json_file, 'r', encoding='utf-8') as f:
        return json.load(f)
    
def get_metadata_for_file(filepath: str, metadata: dict) -> dict:
    """
    Given a file path and metadata, return the metadata for the file.
    """
    try:
        for entry in metadata["files"]:
            if entry["file_path"] in filepath:
                return entry
    except:
        return None  # Return None if the file is not found in metadata
    
def generate_metadata_json(base_dir: Path, output_file: str):
    """
    Scan the base directory for files and generate metadata.json with their relative paths.
    Args:
        base_dir (Path): Base directory to scan for files.
        output_file (str): Path to the output metadata.json file.
    """
    metadata = {"files": []}
    
    # Traverse the base directory
    for file in base_dir.rglob("*"):
        if file.is_file():
            relative_path = file.relative_to(base_dir).as_posix()
            metadata["files"].append({
                "file_path": relative_path,
                "original_folder": file.parent.name  # Use the immediate parent folder
            })
    
    # Write metadata to JSON
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(metadata, f, indent=4, ensure_ascii=False)

    print(f"Metadata saved to {output_file}")


# ====== LANGCHAIN TO READ TEXT PDFS ======= #
def load_pdf_langchain(filepath: str, metadata: dict):
    """
    Load a text-based PDF using LangChain's PyPDFLoader.
    Returns a list of Document objects, one per page.
    """
    loader = PyPDFLoader(filepath)
    documents = loader.load()
    for doc in documents:
        doc.metadata.update({
            "file_type": "pdf",
            "source": str(filepath)
        })
        # Add JSON metadata
        file_metadata = get_metadata_for_file(filepath, metadata)
        if file_metadata:
            doc.metadata.update(file_metadata)
    return documents

def load_pdf_ocr(filepath: str, metadata: dict):
    """
    Load a scanned PDF using OCR.
    Returns multiple Document objects, one per page.
    """
    images = convert_from_path(filepath, poppler_path=POPPLER_PATH) if POPPLER_PATH else convert_from_path(filepath)

    documents = []
    for i, image in enumerate(images):
        text = pytesseract.image_to_string(image)
        if text.strip():
            doc = Document(
                page_content=text.strip(),
                metadata={
                    "page": i + 1,
                    "source": str(filepath),
                    "file_type": "pdf"
                }
            )
            # Add JSON metadata
            file_metadata = get_metadata_for_file(filepath, metadata)
            if file_metadata:
                doc.metadata.update(file_metadata)
            documents.append(doc)
    return documents

"""
To use on AdminBE:

def load_pdf_ocr(filepath: str, metadata: dict):
    images = convert_from_path(filepath)
    doc = fitz.open(filepath)
    zoom = 4
    mat = fitz.Matrix(zoom, zoom)
    count = 0
    document = []
    for p in doc:
        count+=1
    for i in range(count):
        val = f"images/image{i+1}.png"
        page = doc.load_page(i)
        pix = page.get_pixmap(matrix=mat)
        pix.save(val)
        result = reader.readtext(f"image{i+1}.png", detail=0)
        document.append(result[1])
    doc.close()
    documents = []
    for page in document:
        doc = Document(
            page_content=page,
            metadata={
                    "page": i + 1,
                    "source": str(filepath),
                    "file_type": "pdf"
                }
            )
        # Add JSON metadata
        file_metadata = get_metadata_for_file(filepath, metadata)
        if file_metadata:
            doc.metadata.update(file_metadata)
        documents.append(doc)
    return documents
"""

def load_pdf_auto(filepath: str, metadata: dict):
    """
    Attempts to load the PDF text directly. If no text is found, falls back to OCR.
    Returns multiple Document objects, one per page.
    """
    try:
        documents = load_pdf_langchain(filepath, metadata)
        if not any(doc.page_content.strip() for doc in documents):
            documents = load_pdf_ocr(filepath, metadata)
        return documents
    except Exception:
        return load_pdf_ocr(filepath, metadata)

def load_docx(filepath: str, metadata: dict):
    """
    Load a DOCX file and return multiple Document objects, one per non-empty paragraph.
    """
    doc = docx.Document(filepath)
    documents = []
    for i, para in enumerate(doc.paragraphs):
        text = para.text.strip()
        if text:
            doc_object = Document(
                page_content=text,
                metadata={
                    "paragraph": i + 1,
                    "source": str(filepath),
                    "file_type": "docx"
                }
            )
            # Add JSON metadata
            file_metadata = get_metadata_for_file(filepath, metadata)
            if file_metadata:
                doc_object.metadata.update(file_metadata)
            documents.append(doc_object)
    return documents

def load_pptx(filepath: str, metadata: dict):
    prs = Presentation(filepath)
    documents = []
    for i, slide in enumerate(prs.slides):
        slide_text = []
        for shape in slide.shapes:
            if hasattr(shape, "text") and shape.text.strip():
                slide_text.append(shape.text.strip())
        if slide_text:
            doc = Document(
                page_content="\n".join(slide_text),
                metadata={
                    "slide_number": i + 1,
                    "source": str(filepath),
                    "file_type": "pptx"
                }
            )
            # Add JSON metadata
            file_metadata = get_metadata_for_file(filepath, metadata)
            if file_metadata:
                doc.metadata.update(file_metadata)
            documents.append(doc)
    return documents

def load_zip(filepath: str, metadata: dict):
    """
    Load a ZIP file. Extract its contents and load each file using its corresponding loader.
    Return a combined list of Document objects from all contained files.
    """
    documents = []
    with zipfile.ZipFile(filepath, 'r') as zip_ref:
        extract_path = Path(filepath).with_suffix('')
        zip_ref.extractall(extract_path)
        for f in extract_path.glob("**/*"):
            if f.is_file():
                ext = f.suffix.lower()
                if ext == ".pdf":
                    documents.extend(load_pdf_auto(str(f), metadata))
                elif ext == ".docx":
                    documents.extend(load_docx(str(f), metadata))
                elif ext == ".pptx":
                    documents.extend(load_pptx(str(f), metadata))
                elif ext == ".txt":
                    documents.extend(load_text_file(str(f), metadata))
                elif ext == ".zip":
                    documents.extend(load_zip(str(f), metadata))
    return documents

def load_text_file(filepath: str, metadata: dict):
    """
    Load a text file and return multiple Document objects, one per line.
    """
    documents = []
    with open(filepath, 'r', encoding='utf-8') as f:
        for i, line in enumerate(f):
            line = line.strip()
            if line:
                doc = Document(
                    page_content=line,
                    metadata={
                        "line": i + 1,
                        "source": str(filepath),
                        "file_type": "txt"
                    }
                )
                # Add JSON metadata
                file_metadata = get_metadata_for_file(filepath, metadata)
                if file_metadata:
                    doc.metadata.update(file_metadata)
                documents.append(doc)
    return documents

def load_document(filepath: str, metadata: dict = None):
    """
    A single entry point to load different file types.
    Returns a list of Document objects, multiple per file where applicable.
    If metadata is not provided, processes the document without additional metadata.
    """
    ext = Path(filepath).suffix.lower()

    # Handle missing metadata gracefully
    if metadata is None:
        metadata = {}

    try:
        if ext == ".pdf":
            return load_pdf_auto(filepath, metadata)
        elif ext == ".docx":
            return load_docx(filepath, metadata)
        elif ext == ".pptx":
            return load_pptx(filepath, metadata)
        elif ext == ".txt":
            return load_text_file(filepath, metadata)
        elif ext == ".zip":
            return load_zip(filepath, metadata)
        else:
            raise ValueError(f"Unsupported file type: {ext}")
    except Exception as e:
        print(f"Error processing file {filepath}: {e}")
        raise

def load_documents_from_folder(folder_path: str, metadata: dict = None):
    """
    Process all files in a given folder path.
    Args:
        folder_path (str): Path to the folder containing documents.
        metadata (dict): Metadata information from metadata.json (if available).
    Returns:
        List[Document]: A list of Document objects from all files in the folder.
    """
    folder_path_P = Path(folder_path)
    if not folder_path_P.is_dir():
         raise ValueError(f"The specified folder path '{folder_path_P}' does not exist or is not a directory.")
    
    if metadata is None:
        metadata = {}

    documents = []
    # Iterate over all supported files in the folder
    for file in folder_path_P.rglob("*"):
        if file.is_file() and file.suffix.lower() in [".pdf", ".docx", ".txt", ".pptx", ".zip"]:
            # Process the file using the existing loader
            documents.extend(load_document(str(file), metadata))
    return documents