import sys
import unittest
import frappe
from frappe.model.document import Document


def _make_register(**overrides):
    payload = {
        "doctype": "Assembly Dismantling Register",
        "posting_date": "2026-12-03",
        "source_assembly": "TUBE-ASSY-001",
        "source_warehouse": "Stores - AT",
        "qty_to_dismantle": 1,
        "items": [
            {
                "item_code": "SPARE-VALVE-01",
                "qty": 1,
                "disposition": "Recovered Part",
                "target_warehouse": "Stores - AT",
            }
        ],
    }
    payload.update(overrides)
    return frappe.get_doc(payload)


class TestAssemblyDismantlingRegister(unittest.TestCase):
    def test_scrap_requires_reason(self):
        doc = _make_register(
            items=[
                {
                    "item_code": "SCRAP-SEAL-01",
                    "qty": 1,
                    "disposition": "Scrap",
                    "target_warehouse": "Stores - AT",
                    "scrap_reason": "   ",
                }
            ]
        )
        with self.assertRaises(frappe.ValidationError):
            doc.validate()

    def test_zero_dismantle_qty_rejected(self):
        doc = _make_register(qty_to_dismantle=0)
        with self.assertRaises(frappe.ValidationError):
            doc.validate()

    def test_valid_payload_passes_validation(self):
        doc = _make_register()
        doc.validate()
        self.assertIsInstance(doc, Document)


def run_suite():
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(TestAssemblyDismantlingRegister)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    if not result.wasSuccessful():
        sys.exit(1)
