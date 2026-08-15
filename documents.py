from pathlib import Path
from pypdf import PdfReader
import re, tempfile

def extract(filename, data):
    if Path(filename).suffix.lower() == ".pdf":
        with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as f:
            f.write(data); path=f.name
        text = "\n".join(page.extract_text() or "" for page in PdfReader(path).pages)
        Path(path).unlink(missing_ok=True)
        return text
    return data.decode("utf-8", errors="ignore")

def chunks(text, size=900, overlap=120):
    text = re.sub(r"\s+", " ", text).strip()
    out=[]; start=0
    while start < len(text):
        end=min(len(text), start+size)
        if end < len(text):
            cut=text.rfind(". ", start+int(size*.5), end)
            if cut > start: end=cut+1
        out.append(text[start:end].strip())
        if end >= len(text): break
        start=max(start+1, end-overlap)
    return out
