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