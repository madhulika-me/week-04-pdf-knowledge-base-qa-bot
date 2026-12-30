# Week 04 – PDF and Knowledge-base Q&A Bot

## Project summary
A local, beginner-friendly Retrieval-Augmented Generation (RAG) demonstration for a fictional library and examination FAQ. It loads four TXT files, extracts two pages from a fictional PDF, tracks document metadata, chunks text, creates TF-IDF vectors, retrieves evidence and returns source-aware answers.

## Folder structure
```text
week-04-pdf-knowledge-bot/
├── documents/
│   ├── library_membership.txt
│   ├── library_hours.txt
│   ├── exam_rules.txt
│   ├── leave_policy.txt
│   └── fictional_library_exam_handbook.pdf
├── Week_04_PDF_and_Knowledge_Base_QA_Bot.ipynb
├── qa_bot.py
├── manifest.csv
├── evaluation.csv
└── README.md
```

## Run in Jupyter
1. Install Python 3.9+.
2. Install packages:
   ```bash
   pip install numpy pandas scikit-learn pypdf reportlab jupyter
   ```
3. Start Jupyter from this project folder:
   ```bash
   jupyter notebook
   ```
4. Open `Week_04_PDF_and_Knowledge_Base_QA_Bot.ipynb`.
5. Choose **Kernel → Restart & Run All**.
6. Check the generated `manifest.csv` and `evaluation.csv`.

## Run the command-line bot
```bash
python qa_bot.py
```
Ask questions such as `How long can I borrow books?` or `What are the leave rules?`. Type `exit` to stop.

## Implementation notes
- **Documents:** Four short fictional TXT files plus one two-page fictional PDF.
- **Manifest:** filename, source ID, publication date, allowed audience and extraction status.
- **PDF extraction:** `pypdf` extracts both pages. Compare extracted text with the rendered PDF pages; note that text extraction does not preserve visual layout and cannot read image-only text.
- **Chunking:** exactly 100 word tokens are used in the exercise, with 40-word windows and 10-word overlap. Offsets are zero-based.
- **Embeddings/vector storage:** TF-IDF vectors are stored in memory alongside chunk text, source ID, filename and page. This is a local educational vector-store substitute, not a production vector database.
- **RAG comparison:** a generic leave response is compared with an answer grounded in `HANDBOOK-LEAVE-004`.
- **Testing:** notebook tests create `evaluation.csv` from actual test execution. Re-run the notebook after changes.

## Key observations
1. A grounded answer is more specific and traceable than a general answer because it includes policy conditions and a source ID.
2. Chunk overlap helps retain context around boundaries, but too much overlap increases duplicate retrieval.
3. TF-IDF is lightweight and explainable, but semantic similarity is limited compared with transformer embeddings.

## Limitations
- All library and examination content is fictional and is not real institutional policy.
- TF-IDF is not a transformer embedding model.
- The notebook demonstrates retrieval and evidence-based response formatting; it does not connect to a paid LLM API.
- PDF extraction may omit scanned text, complex tables, columns or visual formatting.

## Data provenance
All TXT and PDF documents were authored specifically for this assignment. No external/private documents were used.

## Suggested GitHub details
- **Repository name:** `week-04-pdf-knowledge-base-qa-bot`
- **Description:** `A Python RAG mini-project demonstrating fictional FAQ ingestion, PDF extraction, text chunking, TF-IDF vector retrieval, source-aware Q&A and evaluation tests.`
- **Commit message:** `Add Week 04 PDF and knowledge-base Q&A bot project`
