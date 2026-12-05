import unittest
from projects.structura_ai.solution import Invoice, baseline, evaluate, load_records
from pydantic import ValidationError

class StructuraTests(unittest.TestCase):
    def test_baseline_amount_and_currency(self):
        x=baseline('Invoice ID: A-1\nCurrency: USD\nSubtotal: 15.00\nTotal: 18.25')
        self.assertEqual(x.model_dump(), {'invoice_id':'A-1','currency':'USD','total_minor_units':1825})

    def test_ambiguous_or_missing_total_not_invented(self):
        x=baseline('Invoice ID: A-2\nCurrency: EUR\nTotal: 10.00\nTotal: 20.00')
        self.assertIsNone(x.total_minor_units)
        self.assertIsNone(baseline('Subtotal: 2.00').total_minor_units)

    def test_strict_schema(self):
        with self.assertRaises(ValidationError):
            Invoice(invoice_id='A',currency='USD',total_minor_units=True)

    def test_dataset_splits(self):
        data=load_records()
        self.assertEqual(len(data),30)
        self.assertEqual(len({r['id'] for r in data}),30)
        self.assertEqual(len({r['text'] for r in data}),30)
        self.assertEqual({s:sum(r['split']==s for r in data) for s in ('demo','dev','test')},{'demo':6,'dev':6,'test':18})

    def test_metric_counts_wrong_missing_and_rejected(self):
        expected=[Invoice(invoice_id='A',currency='USD',total_minor_units=100),Invoice(invoice_id='B',currency='EUR',total_minor_units=200)]
        actual=[Invoice(invoice_id='A',currency='EUR',total_minor_units=None),None]
        score=evaluate(expected,actual)
        self.assertEqual((score['tp'],score['fp'],score['fn'],score['rejected']),(1,1,5,1))
        self.assertAlmostEqual(score['field_f1'],.25)
