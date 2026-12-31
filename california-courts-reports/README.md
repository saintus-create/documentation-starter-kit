# California Courts Reports

This directory contains a complete source manifest for 592 California Courts reports (23,333 catalogued pages), including stable IDs, titles, page counts, report landing pages, and official PDF URLs.

The original 592-record catalogue links to official California Courts PDFs. Additional historical sources include both California Courts and U.S. Department of Justice NCJRS archival copies. The extraction pipeline downloads the source PDFs temporarily and commits page-marked UTF-8 text; it does not mirror the PDF binaries.


## Additional report corpus and full text

The independently recovered sources are organized in:

- [Additional source manifest](additional-sources/manifest.json): machine-readable list of **41 PDF extraction targets**. Seventeen are unique additions; 24 are independent source copies of reports already in the 592-record catalogue, retained to add their full text without duplicating catalogue entries.
- [Discovery register](additional-sources/discovery-register.md): source-by-source findings, archival records, series authorities, and clear distinctions between full-text sources and metadata-only discoveries.
- [Full-text directory](full-text/): UTF-8 text files with page markers, generated from source PDFs. Native PDF text is extracted first; Tesseract OCR is applied to sparse pages.
- [Extraction status](full-text/extraction-manifest.json): per-report page count, checksum, OCR page list, and extraction result, written by the importer.
- [Importer](../scripts/import_court_report_text.py) and [GitHub Actions workflow](../.github/workflows/import-court-report-text.yml): reproducible download, extraction, OCR, and commit pipeline.

The 17 unique additions cover historical annual reports (1981, 1982, 1983, 1987), additional Court Statistics Reports (2001, 2003, 2004), language-need/interpreter-use studies (2005–2025), criminal-case disposition reports by race/ethnicity (2016–2018 and 2022), and the 2023 pretrial bias-mitigation report. The 41-target extraction manifest also includes 24 source PDFs that duplicate entries in the original catalogue, so those existing records can receive searchable text.

**Text availability is tracked per file.** A source listed in the manifest is not counted as extracted until the extraction manifest records a successful text file. Google Books records for earlier annual reports (1963–1980) are discovery metadata and partial indexed previews, not full-text copies.
