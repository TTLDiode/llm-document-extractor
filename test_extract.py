import tempfile
import unittest
from pathlib import Path

from extract import Invoice, process, review_reasons


class ExtractTests(unittest.TestCase):
    def test_review(self):
        invoice = Invoice(invoice_number="1", vendor="A", date=None,
                          currency="USD", total=2, confidence=0.5)
        self.assertEqual(len(review_reasons(invoice, 0.8)), 2)

    def test_demo_outputs(self):
        with tempfile.TemporaryDirectory() as temp:
            rows = process([Path("examples/invoice.json")], Path(temp), 0.8, "", True)
            self.assertFalse(rows[0]["needs_review"])
            self.assertTrue((Path(temp) / "invoices.csv").exists())

    def test_pdf_text(self):
        from extract import pdf_text
        text = pdf_text("examples/invoice.pdf")
        self.assertIn("INV-104", text)
        self.assertIn("125.50", text)
