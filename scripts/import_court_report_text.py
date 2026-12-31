#!/usr/bin/env python3
"""Download listed Judicial Council PDFs and produce UTF-8 searchable text."""
import hashlib, json, os, re, subprocess, tempfile, time
from pathlib import Path
import requests
import fitz
from PIL import Image
import io

ROOT = Path("california-courts-reports")
MANIFEST = ROOT / "additional-sources" / "manifest.json"
OUT = ROOT / "full-text"
OUT.mkdir(parents=True, exist_ok=True)
records = json.loads(MANIFEST.read_text(encoding="utf-8"))
session = requests.Session()
session.headers.update({"User-Agent": "California-Courts-Research-Archive/1.0 (source transcription)"})
summary = []
for n, item in enumerate(records, 1):
    target = OUT / (item["id"] + ".txt")
    pdf_path = None
    print(f"[{n}/{len(records)}] {item['year']} {item['title']}", flush=True)
    try:
        response = session.get(item["url"], timeout=(30, 180))
        response.raise_for_status()
        data = response.content
        if not data.startswith(b"%PDF"):
            raise ValueError(f"Source did not return a PDF (content-type={response.headers.get('content-type')})")
        digest = hashlib.sha256(data).hexdigest()
        with tempfile.NamedTemporaryFile(suffix=".pdf") as tmp:
            tmp.write(data); tmp.flush()
            doc = fitz.open(tmp.name)
            chunks = []
            ocr_pages = []
            for pno, page in enumerate(doc, 1):
                txt = page.get_text("text", sort=True).strip()
                if len(re.sub(r"\\s+", "", txt)) < 35:
                    pix = page.get_pixmap(matrix=fitz.Matrix(2, 2), alpha=False)
                    img = Image.open(io.BytesIO(pix.tobytes("png")))
                    try:
                        txt = subprocess.run(["tesseract", "stdin", "stdout", "--psm", "3"], input=pix.tobytes("png"), capture_output=True, check=True).stdout.decode("utf-8", "replace").strip()
                        ocr_pages.append(pno)
                    except Exception:
                        pass
                chunks.append(f"\\n\\n--- PAGE {pno} ---\\n\\n{txt}")
            header = [
                item["title"], f"Year: {item['year']}", f"Source: {item['source']}",
                f"Official/source PDF: {item['url']}", f"Source record: {item.get('source_record','')}",
                f"PDF pages: {len(doc)}", f"SHA-256: {digest}",
                f"Extraction: PyMuPDF text; OCR fallback on {len(ocr_pages)} sparse pages.",
                "Note: page markers preserve the original PDF page sequence."
            ]
            target.write_text("\\n".join(header) + "\\n" + "".join(chunks), encoding="utf-8")
            summary.append({"id":item["id"],"year":item["year"],"title":item["title"],"pages":len(doc),"sha256":digest,"text_file":str(target),"ocr_pages":ocr_pages,"characters":target.stat().st_size,"status":"extracted"})
            doc.close()
    except Exception as e:
        print(f"FAILED: {e}", flush=True)
        summary.append({"id":item["id"],"year":item["year"],"title":item["title"],"url":item["url"],"status":"failed","error":str(e)})
        continue

(OUT / "extraction-manifest.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False)+"\\n", encoding="utf-8")
failed = [x for x in summary if x["status"] != "extracted"]
if failed:
    print(f"Completed with {len(failed)} failures out of {len(summary)}.")
else:
    print(f"Extracted all {len(summary)} reports into UTF-8 text.")
