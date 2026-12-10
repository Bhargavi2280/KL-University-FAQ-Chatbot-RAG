# KL University FAQ Chatbot

## Project Overview
The KL University FAQ Chatbot is a Retrieval-Augmented Generation (RAG) based chatbot that answers questions about KL University using information from a provided FAQ dataset.

It helps users find information about admissions, academic programs, fees, eligibility, placements, campus facilities, hostels, and other university-related topics.

## Technologies Used
- Python
- Streamlit
- Pandas
- Sentence Transformers
- FAISS
- Groq API
- Python-dotenv

## Project Structure

```text
SimplyFI_RAG_Chatbot/
│
├── app.py
├── data_loader.py
├── embeddings.py
├── vector_store.py
├── rag_pipeline.py
├── requirements.txt
├── README.md
├── .env
│
└── data/
    └── kl_university_faq.csv
```

## How It Works

1. **Data Loading:** Loads and processes the KL University FAQ dataset using Pandas.
2. **Text Embeddings:** Converts FAQ documents into numerical vectors using Sentence Transformers.
3. **Vector Database:** Stores embeddings in a FAISS index.
4. **Retrieval:** Finds relevant documents based on the user's question.
5. **Response Generation:** Sends the retrieved context and question to the Groq language model.
6. **Answer Display:** Displays the generated answer through a Streamlit interface.

## Installation and Setup

### 1. Clone or download the project

Download the project and open its folder in VS Code.

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure API key

Create a `.env` file in the project root directory:

```env
GROQ_API_KEY=your_groq_api_key
```

Replace the placeholder with your own API key. Never share or upload this file.

### 4. Run the application

```bash
python -m streamlit run app.py
```

Open the local URL displayed in the terminal.

## Features

- Answers KL University-related questions.
- Retrieves relevant information using semantic search.
- Supports paraphrased questions.
- Provides campus-wise academic program information.
- Answers admission, fee, eligibility, placement, and hostel queries.
- Refuses unrelated questions when information is unavailable in the dataset.

## Testing

The chatbot was tested with:
- Factual questions
- Paraphrased questions
- Campus-wise program questions
- Admission and fee questions
- Placement and hostel questions
- Out-of-dataset questions

Expected response for unavailable information:

`I could not find this information in the provided dataset.`

## Conclusion

The KL University FAQ Chatbot demonstrates the implementation of a RAG pipeline using embeddings, FAISS vector search, and a Large Language Model to provide context-based answers through a user-friendly Streamlit application.

## Developed By

**Budiga Bhargavi**  
**2023-27**
