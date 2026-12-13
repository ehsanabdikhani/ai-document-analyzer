i need a way to extract data from non-txt files, in another project i used docx python lib for extracting data from .docx fils and it worked well, i use pandas for xlxs csv and table format files now i need a way to read pdf data.

12/11/2026 11:09 AM


---

i tried pypdf for reading pdf data it woked well on most of files but it cant detect data from pdf files containing image.

12/11/2026 11:21 AM

---

i tried docling for extracting pdf data it uses hugging face open source ocr models for pdf files it worked well but slow (at least in my machine), i use docling for extracting pdf data and other mentioned tools for other files.

12/11/2026 12:45 PM

---

now i have to extract raw data from each file, i read each file and store its data as json and i use hash of the file to save json so i dont process same file again

12/11/2026 1:39 PM

---

raw data extraction part is almost complete now i need to create a structure that satisfies project requirements and can contain all of data in each document, In any document, the data can be categorized into two types: either an event occurs involving certain individuals or companies, or existing information is updated—for instance, an individual’s university degree or their national ID number.

12/12/2026 12:21 PM

---

structures are created

person(
        name TEXT NOT NULL PRIMARY KEY,
        id TEXT,
        relations TEXT, 
        data TEXT 
        )

company(
        name TEXT NOT NULL PRIMARY KEY,
        id TEXT,
        relations TEXT,
        sabt TEXT, 
        data TEXT 
        )
    
event(
        name TEXT NOT NULL PRIMARY KEY,
        date TEXT,
        companies TEXT,
        data TEXT 
        )

every document is talking about these data, some relations are created, personal and company info updates, or an event is happened inside a company.

12/12/2026 8:43 PM (commited one day later)

---

now i have to implement api part, almost other parts are related to llm api:

- extracting these relations and events from text
- answering to user questions based on extracted data

12/12/2026 9:34 PM (commited a day later)

---