# California Courts Reports

This directory contains a complete source manifest for 592 California Courts reports (23,333 catalogued pages), including stable IDs, titles, page counts, report landing pages, and official PDF URLs.

The source PDFs are hosted by the California Courts. This initial commit records and organizes the authoritative source links; it does not claim that PDF binaries have been mirrored into this repository. Each source card links directly to the official PDF.


## Additional report corpus and full text

The independently recovered sources are organized in:

- [Additional source manifest](additional-sources/manifest.json): machine-readable list of **17 unique additional report sources** with publication year, title, source, and direct PDF URL.
- [Discovery register](additional-sources/discovery-register.md): source-by-source findings, archival records, series authorities, and clear distinctions between full-text sources and metadata-only discoveries.
- [Full-text directory](full-text/): UTF-8 text files with page markers, generated from source PDFs. Native PDF text is extracted first; Tesseract OCR is applied to sparse pages.
- [Extraction status](full-text/extraction-manifest.json): per-report page count, checksum, OCR page list, and extraction result, written by the importer.
- [Importer](../scripts/import_court_report_text.py) and [GitHub Actions workflow](../.github/workflows/import-court-report-text.yml): reproducible download, extraction, OCR, and commit pipeline.

The additional unique-report corpus covers historical annual reports (1981, 1982, 1983, 1987), Court Statistics Reports (1998–2008 where located), the recurring language-need/interpreter-use studies (2005–2025), criminal-case disposition reports by race/ethnicity, family-law and self-help evaluations, and the 2023 pretrial bias-mitigation report.

**Text availability is tracked per file.** A source listed in the manifest is not counted as extracted until the extraction manifest records a successful text file. Google Books records for earlier annual reports (1963–1980) are discovery metadata and partial indexed previews, not full-text copies.
