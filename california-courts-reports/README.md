# California Courts Reports

This directory contains the original 592-report catalogue (23,333 catalogued pages) plus 15 additional unique reports recovered from independent archives and Judicial Council publication series, for 607 distinct report records.

The original 592-record catalogue links to official California Courts PDFs. Additional historical sources include both California Courts and U.S. Department of Justice NCJRS archival copies. The extraction pipeline downloads the source PDFs temporarily and commits page-marked UTF-8 text; it does not mirror the PDF binaries.


## Additional report corpus and full text

The independently recovered sources are organized in:

- [Additional source manifest](additional-sources/manifest.json): machine-readable list of **43 PDF extraction targets**. Fifteen are unique additions; 28 are independent source copies of reports already in the 592-record catalogue, retained to add their full text without duplicating catalogue entries.
- [Discovery register](additional-sources/discovery-register.md): source-by-source findings, archival records, series authorities, and clear distinctions between full-text sources and metadata-only discoveries.
- [Searchable full-text index](full-text/README.md): links to all 43 extracted report texts, with page counts, character counts, OCR-page counts, and source PDF links. The individual UTF-8 files preserve page markers.
- [Extraction status](full-text/extraction-manifest.json): per-report page count, checksum, OCR page list, and extraction result, written by the importer.
- [Importer](../scripts/import_court_report_text.py) and [GitHub Actions workflow](../.github/workflows/import-court-report-text.yml): reproducible download, extraction, OCR, and commit pipeline.

The 15 unique additions cover historical annual reports (1981, 1982, 1983, 1987), language-need/interpreter-use studies (2005–2025), criminal-case disposition reports by race/ethnicity (2016–2018), a 2003 self-represented-litigant action-plan report, a 2004 court-interpreter report, and the 2023 pretrial bias-mitigation report. The 43-target extraction manifest also includes 28 independent source copies of reports already in the original catalogue.

**Text extraction is complete: 43 of 43 targets succeeded.** The committed text corpus contains 4,465 PDF pages and 48,452,943 UTF-8 characters. OCR fallback was applied to 298 sparse pages. Per-document checksums and OCR page details are recorded in the extraction manifest. Google Books records for earlier annual reports (1963–1980) are discovery metadata and partial indexed previews, not full-text copies.
