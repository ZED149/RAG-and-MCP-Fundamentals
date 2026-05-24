from mcp.server.fastmcp import FastMCP
from pydantic import Field
from mcp.server.fastmcp.prompts import base

mcp = FastMCP("DocumentMCP", log_level="ERROR")


docs = {
    "deposition.md": "This deposition covers the testimony of Angela Smith, P.E.",
    "report.pdf": "The report details the state of a 20m condenser tower.",
    "financials.docx": "These financials outline the project's budget and expenditures.",
    "outlook.pdf": "This document presents the projected future performance of the system.",
    "plan.md": "The plan outlines the steps for the project's implementation.",
    "spec.txt": "These specifications define the technical requirements for the equipment.",
}

# TOOLS
@mcp.tool(
    name='read_file',
    description="Reads the content of the file"
)
def read_file(
        doc_id: str = Field(description="ID of the document to read")
):
    if doc_id not in docs:
        raise ValueError("doc_id cannot be none")
    return docs[doc_id]

@mcp.tool(
    name="write_document",
    description="Writes the content to the document"
)
def write_document(
    doc_id: str = Field(description="ID of the document to write on"),
    content: str = Field(description="content to write")
):
    if doc_id not in docs:
        raise ValueError("doc_id cannot be none")
    docs[doc_id] += ("\n" + content)


# RESOURCES
@mcp.resource(
    "docs://documents",
    mime_type="application/json"
)
def list_docs() -> list[str]:
    return list(docs.keys())

@mcp.resource(
    "docs://documents/{doc_id}",
    mime_type="plain/text"
)
def fetch_doc(doc_id: str) -> str:
    if doc_id not in docs:
        raise ValueError(f"doc_id{doc_id} not found")
    return docs[doc_id]

# PROMPTS
@mcp.prompt(
    name="Format",
    description="Formats the content of the file in markdown."
)
def format_doc(
    doc_id: str = Field(description="ID of the document to be formatted")
) -> list[base.Message]:
    prompt = '''
Your goal is to reformat a document to be written with markdown syntax.

The id of the document you need to reformat is:
<document_id>
doc_id
</document_id>

Add in headers, bullet points, tables, etc as necessary. Feel free to add in examples.
Use the 'write_document' tool to edit the document.
'''

    return [base.UserMessage(prompt)]

# TODO: Write a prompt to summarize a doc


if __name__ == "__main__":
    mcp.run(transport="stdio")
