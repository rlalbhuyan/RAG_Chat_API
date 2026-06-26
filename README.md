This is dummy project to demonstrate RAG by using LangChain to combine multiple sources of information from different location and format and club together for generating response from the uploaded sources.
The source can be local file or remote(http) URL. The file type can be pdf, txt or html for merging.
Entire implementation has been done by using API and UI has not been built to demonstrate backend process.
The tool used as below:
1.  Python
2.  RAG
3.  OpenAI
4.  FastAPI
5.  Chunking
6.   Vector database
7.   Embeddings
8.  ChromaDB
9.  SqlLite

How to deploy the project at local environment:
Get the code at local environment
Start the main application by executing command **c:\an_tut\RAG\RAG_Chat_API>python.exe ManageRAGDB.py**
The URL and respective output are below:

http://localhost:8800/actions - below are various URLs can be trggered.
<p align="left">{
  "URI to Access": [
    {
      "Serial": "1",
      "URI": "/AddSource",
      "Action": "Add Resource to Database",
      "Method": "Post"
    },
    {
      "Serial": "2",
      "URI": "/RemoveSource",
      "Action": "Remove Resource from Database",
      "Method": "Post"
    },
    {
      "Serial": "3",
      "URI": "/ListSource",
      "Action": "List Resources",
      "Method": "Get"
    },
    {
      "Serial": "4",
      "URI": "/Question",
      "Action": "Ask a question",
      "Method": "Post"
    },
    {
      "Serial": "5",
      "URI": "/actions",
      "Action": "List of URI for action",
      "Method": "Post"
    },
    {
      "Serial": "6",
      "URI": "/loadOnMemory",
      "Action": "List of URI for action",
      "Method": "Post"
    }
  ]
}</p>

http://localhost:8800/questions?question=why%20join%20the%20open%20group  - empty response
<p align="left">{
  "Response": {
    "ids": [
      []
    ],
    "embeddings": null,
    "documents": [
      []
    ],
    "uris": null,
    "included": [
      "metadatas",
      "documents",
      "distances"
    ],
    "data": null,
    "metadatas": [
      []
    ],
    "distances": [
      []
    ]
  }
}</p>

http://localhost:8800/questions?question=what%20is%20risk%20management - empty response
<p align="left">{
  "Response": {
    "ids": [
      []
    ],
    "embeddings": null,
    "documents": [
      []
    ],
    "uris": null,
    "included": [
      "metadatas",
      "documents",
      "distances"
    ],
    "data": null,
    "metadatas": [
      []
    ],
    "distances": [
      []
    ]
  }
}</p>

http://localhost:8800/ListSource
<p align="left">{
  "Response": []
}</p>
Execute below URL sequentially for adding sources:
<p align="left">http://localhost:8800/AddSource?source=https://enos.itcollege.ee/~jpoial/allalaadimised/reading/Java-Interview-Questions.pdf</p>
<p align="left">http://localhost:8800/AddSource?source=https://github.com/selva86/datasets/blob/master/sample.txt</p>
<p align="left">http://localhost:8800/AddSource?source=C:\ranjan\togaf1\White Paper 1.pdf</p>
<p align="left">http://localhost:8800/AddSource?source=C:\ant_tut\RAG\RAG_Chat_API\Foundation.pdf</p>
<p align="left">http://localhost:8800/AddSource?source=C:\ant_tut\RAG\RAG_Chat_API\nvda_news_1.txt</p>

http://localhost:8800/loadOnMemory  --all the above sources are added in the repository. Those links are permanently stored as data.json at local environment.
<p align="left">{
  "RAG Source Details": [
    {
      "id": 1,
      "Type": "pdf",
      "Location": "remote",
      "link": "https://enos.itcollege.ee/~jpoial/allalaadimised/reading/Java-Interview-Questions.pdf"
    },
    {
      "id": 2,
      "Type": "txt",
      "Location": "remote",
      "link": "https://github.com/selva86/datasets/blob/master/sample.txt"
    },
    {
      "id": 3,
      "Type": "pdf",
      "Location": "local",
      "link": "C:\\ranjan\\togaf1\\White Paper 1.pdf"
    },
    {
      "id": 4,
      "Type": "pdf",
      "Location": "local",
      "link": "C:\\ant_tut\\RAG\\RAG_Chat_API\\Foundation.pdf"
    },
    {
      "id": 5,
      "Type": "txt",
      "Location": "local",
      "link": "C:\\ant_tut\\RAG\\RAG_Chat_API\\nvda_news_1.txt"
    }
  ]
}</p>

In case you want to remove any source, please execute the below URL for removing any source.
<p align="left">http://localhost:8800/RemoveSource?sourceId=2</p>

Execute the below URL for loading the sources on memory by chunking, embeddings, converting to Vector and storing on Chroma DB

<p align="left">http://localhost:8800/loadMemory -- all the resources will be loaded on Chroma DB for searching
</p>
<p align="left">Search the initial question with below URL and this time, you will have responses:</p>

<p align="left">http://localhost:8800/questions?question=why%20join%20the%20open%20group</p>
<p align="left">{
  "Response": {
    "ids": [
      [
        "doc_2a111bdd_122"
      ]
    ],
    "embeddings": null,
    "documents": [
      [
        "An Introduction to the TOGAF® Standard, 10th Edition \n \nwww.opengroup.org A W h i t e  P ap e r  P u b l i s h ed  b y T h e  O p e n  Gr o u p 44 \nAbout The Open Group \nThe Open Group is a global consortium that enables the achievement of business objectives through \ntechnology standards. With more than 870 member organizations, we have a diverse membership that spans \nall sectors of the technology community – customers, systems and solutions suppliers, tool vendors, \nintegrators and consultants, as well as academics and researchers. \nThe mission of The Open Group is to drive the creation of Boundaryless Information Flow™ achieved by:  \n• Working with customers to capture, understand, and address current and emerging requirements, \nestablish policies, and share best practices \n• Working with suppliers, consortia, and standards bodies to develop consensus and facilitate \ninteroperability, to evolve and integrate specifications and open source technologies"
      ]
    ],
    "uris": null,
    "included": [
      "metadatas",
      "documents",
      "distances"
    ],
    "data": null,
    "metadatas": [
      [
        {
          "page_label": "44",
          "page": 43,
          "author": "The Open Group",
          "producer": "Microsoft® Office Word 2007",
          "source": "C:\\ranjan\\togaf1\\White Paper 1.pdf",
          "creator": "Microsoft® Office Word 2007",
          "subject": "The Open Group",
          "moddate": "2022-07-12T09:52:37+01:00",
          "file_type": "pdf",
          "source_file": "White Paper 1.pdf",
          "title": "TOGAF Introduction",
          "total_pages": 44,
          "content_length": 969,
          "creationdate": "2022-07-12T09:52:37+01:00",
          "doc_index": 122
        }
      ]
    ],
    "distances": [
      [0.941297113895416]
    ]
  }
}</p>

<p align="left">http://localhost:8800/questions?question=what%20is%20risk%20management</p>
<p align="left">
{
  "Response": {
    "ids": [
      [
        "doc_94a17cf1_57"
      ]
    ],
    "embeddings": null,
    "documents": [
      [
        "theknowledgeacademy\n© The Knowledge Academy Ltd\nCopyright © The Open Group 2022\nRisk Management\n The ISO 31000 definition of “risk” is the “effect of uncertainty on objectives”.\n The ISO 31000 definition of risk management is “coordinated activities to direct and control an  \norganization with regard to risk”.\n Risk management is about striking a balance between positive and negative outcomes resulting  \nfrom the realization of either opportunities or threats."
      ]
    ],
    "uris": null,
    "included": [
      "metadatas",
      "documents",
      "distances"
    ],
    "data": null,
    "metadatas": [
      [
        {
          "title": "TOGAF EA Foundation - Delegate Pack v1.3",
          "creationdate": "2023-10-15T14:40:23+04:00",
          "producer": "Adobe PDF Library 20.6.74",
          "lastsaved": "18/04/2023 04:00:00",
          "source_file": "Foundation.pdf",
          "author": "Jyoti Yadav",
          "moddate": "2023-10-15T14:40:56+04:00",
          "creator": "Microsoft® PowerPoint® for Microsoft 365",
          "page": 57,
          "created": "18/04/2023 04:00:00",
          "doc_index": 57,
          "articulatepath": "TOGAF Foundation and Practitioner - Foundation Slides",
          "file_type": "pdf",
          "page_label": "58",
          "content_length": 467,
          "articulateguid": "5153DAB9-FE2C-4FD0-A0DC-EE342CF84822",
          "source": "C:\\ant_tut\\RAG\\RAG_Chat_API\\Foundation.pdf",
          "total_pages": 282
        }
      ]
    ],
    "distances": [
      [0.397014498710632]
    ]
  }
}
</p>
</

