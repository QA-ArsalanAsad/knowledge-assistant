from pathlib import Path

# this function takes a whole file and returns it as a string
def read_file(path: Path) -> str:
    text = path.read_text(encoding="utf-8")
    return text

# this function looks through documents and returns every .txt and .md file
def find_documents(folder: Path) -> list[Path]:
    docs = []
    #iterdir runs the code once for each item in the folder
    for path in folder.iterdir():
        if path.suffix in [".txt", ".md"]:
            docs.append(path)
    return sorted(docs)