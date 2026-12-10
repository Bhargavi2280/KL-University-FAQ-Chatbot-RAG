
import pandas as pd
import os

def load_dataset():
    file_path = os.path.join("data", "kl_university_faq.csv")

    print("File path:", os.path.abspath(file_path))
    print("File exists:", os.path.exists(file_path))

    if not os.path.exists(file_path):
        raise FileNotFoundError("CSV file not found!")

    print("File size:", os.path.getsize(file_path), "bytes")

    df = pd.read_csv(file_path)

    # Normalize column names
    df.columns = df.columns.str.strip().str.lower()

    # Remove rows without questions or answers
    df = df.dropna(subset=["question", "answer"])

    # Clean text
    df["question"] = df["question"].astype(str).str.strip()
    df["answer"] = df["answer"].astype(str).str.strip()

    # Remove empty rows
    df = df[
        (df["question"] != "") &
        (df["answer"] != "")
    ]

    documents = []

    for _, row in df.iterrows():
        document = (
            f"Question: {row['question']}\n"
            f"Answer: {row['answer']}\n"
            f"Category: {row['category']}"
        )
        documents.append(document)

    metadata = df.to_dict(orient="records")

    print("Dataset loaded successfully!")
    print("Dataset cleaning completed!")
    print("Total documents:", len(documents))
    print("First document:")
    print(documents[0])

    return documents, metadata


if __name__ == "__main__":
    documents, metadata = load_dataset()
