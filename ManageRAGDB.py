import uvicorn
from fastapi import FastAPI
from fastapi import Request
from fastapi.responses import JSONResponse
from sentence_transformers import SentenceTransformer
from chromadb.utils import embedding_functions
import json
import ManageRAGUtil
import File_Operation

app = FastAPI()

@app.get("/")
@app.get("/ListSource")
async def list_source(request: Request):
    resources = File_Operation.read_json_array("./data.json")
    return JSONResponse(content={
        "RAG Source Details": resources
    })

@app.get("/loadOnMemory")
async def actions(request: Request):
    resources = File_Operation.read_json_array("./data.json")
    for url in resources:
        print(f"Id is {url["id"]} Type is {url["Type"]} location is {url["Location"]} and path {url["link"]}")
        if url["Type"] == "pdf" and url["Location"] == "local":
            docs = ManageRAGUtil.process_all_pdfs(url["link"])
        if url["Type"] == "pdf" and url["Location"] == "remote":
            docs = ManageRAGUtil.process_all_pdfs(url["link"])
        if url["Type"] == "txt" and url["Location"] == "local":
            docs = ManageRAGUtil.process_all_texts(url["link"])
        if url["Type"] == "txt" and url["Location"] == "remote":
            docs = ManageRAGUtil.process_remote_text(url["link"])
        if docs is not None:
            chunks = ManageRAGUtil.split_documents(docs)
            vs = ManageRAGUtil.VectorStore()
            embedding_manager = ManageRAGUtil.EmbeddingManager()
            texts = [doc.page_content for doc in chunks]
            embeddings = embedding_manager.generate_embeddings(texts)
            vs.add_documents(chunks, embeddings)
    return JSONResponse(content={
        "Response": "Resources uploaded successfully"
    })

@app.get("/questions")
async def ask_question(question: str):
    print(question)
    vs = ManageRAGUtil.VectorStore()
    collection = vs.client.get_collection(name="pdf_documents")
    results = collection.query(query_texts=[question],n_results=1)

    return JSONResponse(content={
        "Response": results
    })

@app.get("/AddSource")
async def add_source(source: str):
    id: int = 0
    type: str = None
    location: str = None
    link: str = None
    max_id: int = 0
    if source.endswith("pdf"):
        type = "pdf"
    if source.endswith("txt"):
        type = "txt"
    if source.startswith("http"):
        location = "remote"
    else:
        location = "local"
    link = source

    resources = File_Operation.read_json_array("./data.json")
    for url in resources:
        print(f"Id is {url["id"]} Type is {url["Type"]} location is {url["Location"]} and path {url["link"]}")
        if url["id"]>max_id:
            max_id = url["id"]
    id = max_id+1
    resources.append({"id": id, "Type": type, "Location": location, "link": link})
    File_Operation.write_json_array("./data.json", resources)
    return JSONResponse(content={
        "Response": resources
    })

@app.get("/RemoveSource")
async def remove_source(sourceId: int):
    resources = File_Operation.read_json_array("./data.json")
    for url in resources:
        print(f"Id is {url["id"]} Type is {url["Type"]} location is {url["Location"]} and path {url["link"]}")
        if url["id"]==sourceId:
            resources.remove(url)
    File_Operation.write_json_array("./data.json", resources)
    return JSONResponse(content={
        "Response": resources
    })

@app.get("/actions")
async def actions(request: Request):
    return JSONResponse(content={
        "URI to Access": [{"Serial": "1", "URI":"/AddSource", "Action":"Add Resource to Database","Method": "Post"},
                          {"Serial": "2", "URI":"/RemoveSource","Action":"Remove Resource from Database","Method": "Post"},
                          {"Serial": "3", "URI":"/ListSource","Action":"List Resources","Method": "Get"},
                          {"Serial": "4", "URI":"/Question","Action":"Ask a question","Method": "Post"},
                          {"Serial": "5", "URI":"/actions","Action":"List of URI for action","Method": "Post"},
                          {"Serial": "6", "URI":"/loadOnMemory","Action":"List of URI for action", "Method":"Post"}]
    })

if __name__ == "__main__":

    uvicorn.run("ManageRAGDB:app", host="127.0.0.1", port=8800, reload=True)
