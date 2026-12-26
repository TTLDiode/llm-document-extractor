# LLM Document Extractor

Extract invoice fields from text-based PDFs using OpenAI structured outputs and
Pydantic validation. Batch results are written to JSON and CSV with a review flag.

## Quick start

Use Python 3.10 or newer.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python extract.py --demo examples/invoice.json examples/uncertain.json
python -m unittest discover
```

Inspect `output/invoices.json` and `output/invoices.csv`. Demo mode reads synthetic
structured fixtures and exercises validation and export without an API key.

## Extract real PDFs

Set `OPENAI_API_KEY` in your environment, then run

```bash
python extract.py examples/invoice.pdf --threshold 0.8 --model gpt-4o-mini
```

Text is sent to the OpenAI API and may incur charges. Only use documents you are
authorized to send. Scanned PDFs require OCR before use. Model confidence is a
self-reported estimate and is not calibrated. Missing fields and low confidence
trigger human review. API failures can interrupt a batch; rerun after resolving
the error. The example does not verify invoice totals against line items.
