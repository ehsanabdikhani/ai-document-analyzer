🤖 AI Document Analyzer

---

![Alt text](main.png)

---

An AI-powered application for extracting and organizing information from documents.

📌 About

AI Document Analyzer is a document processing tool that extracts useful information from different file formats using Python libraries, OCR, and AI embedding models.

It identifies and organizes information about people, companies, and events, storing the extracted data in an SQLite database.

🗃️ Database

The project uses three main tables:

Person

Stores information about individuals extracted from documents.

| Column        | Description          |
| ------------- |:-------------:|
| name      | Person's name (Primary Key) |
| id      | Person identifier | 
| relations | Relationships with other entities | 
| date | Additional extracted information | 

Company

Stores information about identified companies.


| Column        | Description          |
| ------------- |:-------------:|
| name      | Company name (Primary Key) |
| id      | Company identifier | 
| relations | Relationships with other entities | 
| sabt | Company registration information | 
| data | Additional company information | 

Event

Stores information about events identified in documents.


| Column        | Description          |
| ------------- |:-------------:|
| name      | Event name (Primary Key) |
| date      | event date | 
| companies | Associated companies | 
| data | Additional event information | 

The relations, companies, and data fields can contain JSON-formatted information to support flexible data storage.

   - counterpart : name of counterpart
   - description : description
   - date : date


Install dependencies

```
pip install -r requirements.txt
```

Install Tesseract OCR

Install Tesseract separately and make sure its required language data files (.traineddata) are available.

Configure your API key

Create a .env file:

```
API_KEY=your_api_key
```
🚀 Run

Start the application:

```
streamlit run streamlit.py
```

an example of asking question :

![Alt text](sample_1.png)

![Alt text](sample_2.png)
