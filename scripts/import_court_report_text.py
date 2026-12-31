#!/usr/bin/env python3
"""Download every catalogued Judicial Council PDF and create page-preserving UTF-8 text."""
import concurrent.futures, hashlib, json, re, subprocess, tempfile, threading
from pathlib import Path
import requests
import fitz

ROOT = Path("california-courts-reports")
MANIFEST = ROOT / "additional-sources" / "manifest.json"
OUT = ROOT / "full-text"
OUT.mkdir(parents=True, exist_ok=True)
records = json.loads(MANIFEST.read_text(encoding="utf-8"))
prior_path = OUT / "extraction-manifest.json"
prior = {}
if prior_path.exists():
    try:
        prior = {x["id"]: x for x in json.loads(prior_path.read_text(encoding="utf-8"))}
    except Exception:
        prior = {}
local = threading.local()

def get_session():
    if not hasattr(local, "session"):
        local.session = requests.Session()
        local.session.headers.update({"User-Agent": "California-Courts-Research-Archive/1.0"})
    return local.session

def extract(n_item):
    n, item = n_item
    target = OUT / (item["id"] + ".txt")
    old = prior.get(item["id"])
    if target.exists() and old and old.get("status") == "extracted":
        return old
    print(f"[{n}/{len(records)}] {item['year']} {item['title']}", flush=True)
    try:
        response = get_session().get(item["url"], timeout=(30, 180))
        response.raise_for_status()
        data = response.content
        if not data.startswith(b"%PDF"):
            raise ValueError(f"Source did not return a PDF (content-type={response.headers.get('content-type')})")
        digest = hashlib.sha256(data).hexdigest()
        with tempfile.NamedTemporaryFile(suffix=".pdf") as tmp:
            tmp.write(data)
            tmp.flush()
            doc = fitz.open(tmp.name)
            chunks, ocr_pages = [], []
            for pno, page in enumerate(doc, 1):
                txt = page.get_text("text", sort=True).strip()
                if len(re.sub(r"\\s+", "", txt)) < 35:
                    pix = page.get_pixmap(matrix=fitz.Matrix(2, 2), alpha=False)
                    try:
                        ocr = subprocess.run(["tesseract", "stdin", "stdout", "--psm", "3"],
                            input=pix.tobytes("png"), capture_output=True, check=True, timeout=120)
                        txt = ocr.stdout.decode("utf-8", "replace").strip()
                        ocr_pages.append(pno)
                    except Exception as err:
                        txt = txt + f"\\n[OCR ERROR: {err}]"
                chunks.append(f"\\n\\n--- PAGE {pno} ---\\n\\n{txt}")
            header = [item["title"], f"Year: {item['year']}", f"Source: {item['source']}",
                f"Official/source PDF: {item['url']}", f"Source record: {item.get('source_record', '')}",
                f"PDF pages: {len(doc)}", f"SHA-256: {digest}",
                f"Extraction: PyMuPDF text; Tesseract OCR fallback on {len(ocr_pages)} sparse pages.",
                "Page markers preserve the original PDF page sequence."]
            target.write_text("\\n".join(header) + "\\n" + "".join(chunks), encoding="utf-8")
            result = {"id":item["id"],"year":item["year"],"title":item["title"],
                "pages":len(doc),"sha256":digest,"text_file":str(target),
                "ocr_pages":ocr_pages,"characters":target.stat().st_size,"status":"extracted"}
            doc.close()
            print(f"EXTRACTED: {item['id']} ({result['pages']} pages)", flush=True)
            return result
    except Exception as err:
        print(f"FAILED: {item['id']} {item['url']} :: {err}", flush=True)
        return {"id":item["id"],"year":item["year"],"title":item["title"],
            "url":item["url"],"status":"failed","error":str(err)}

with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
    summary = list(pool.map(extract, enumerate(records, 1)))
summary.sort(key=lambda x: x["id"])
(prior_path).write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\\n", encoding="utf-8")
failed = [x for x in summary if x["status"] != "extracted"]
print(f"Finished: {len(summary)-len(failed)} extracted/present; {len(failed)} failed.", flush=True)
if failed:
    print("Failed IDs: " + ", ".join(x["id"] for x in failed), flush=True)
