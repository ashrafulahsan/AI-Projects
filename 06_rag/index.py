from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader

# PDF file path
pdf_path = Path(__file__).parent / "nodejs.pdf"

# Create PDF loader
loader = PyPDFLoader(file_path=pdf_path)

# Load PDF documents
docs = loader.load()

# Print 13th page content
print("################## Page 13 Content ##################")
print(docs[12].page_content)

# Print metadata
print("################## Page 13 Metadata ##################")
print(docs[12].metadata)

