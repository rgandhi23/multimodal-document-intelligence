# Multimodal Document Intelligence

Extract invoice fields from PDFs and images with page-level evidence. The API renders PDF pages, sends each page image to a vision model, validates structured JSON, and returns fields with a source page, quotation, and confidence. A review flag is raised for missing evidence, low confidence, or inconsistent totals.

## Demo

```bash
python3.12 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
export OPENAI_API_KEY=... # keep this out of Git
uvicorn app:app --reload
```

Open `http://localhost:8000`, upload a PDF/PNG/JPEG, and inspect the extracted JSON and source images. The file is processed in memory and is not saved. API documentation: `/docs`.

Generate a synthetic test invoice with `python examples/generate_sample.py`. It writes `sample-invoice.png` locally; no private document is needed for the demo.

The model is asked to return `vendor`, `invoice_number`, `invoice_date`, `subtotal`, `tax`, `total`, and `currency`. Every populated field carries `value`, `page`, `quote`, and `confidence`. The response retains per-page rendered images as data URLs for visual verification.

## Design and limits

- PDF rendering: PyMuPDF; image input: Pillow. Pages are resized to limit request size.
- Vision extraction: OpenAI Responses API with a strict JSON schema. Each page is analyzed separately so citations refer to a known page.
- Validation: page bounds, evidence presence, confidence range, and subtotal + tax versus total (tolerance 0.02). A flagged result must be reviewed by a person.
- Limit: 8 pages or 10 MB per upload. Scanned PDFs work after rendering. Images and invoices are untrusted input; no embedded instruction should be followed.
- This is a portfolio prototype. It does not claim OCR bounding boxes, handwriting accuracy, or regulatory compliance. Test on documents you have the right to process.

Run deterministic validation tests without an API key: `python -m unittest discover -s tests -v`.

## Next experiments

Create a labeled sample set of invoices with varied layouts and low-quality scans, then report field accuracy, evidence correctness, cost per page, and p95 latency. Add bounding boxes only after measuring page-level performance.
