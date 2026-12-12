import unittest
from app import request_reservation


class ReservationTests(unittest.TestCase):
    def test_available_book_yields_request_confirmation_only(self):
        result = request_reservation("livro-001")
        self.assertEqual(result.status, "accepted")
        self.assertEqual(result.book_id, "LIVRO-001")
        self.assertIn("nenhum dado foi armazenado", result.message)
        self.assertIn("não confirma uma reserva real", result.message)

    def test_unavailable_book_is_rejected(self):
        result = request_reservation("LIVRO-002")
        self.assertEqual(result.status, "unavailable")
        self.assertIn("nenhum pedido foi registrado", result.message)

    def test_unknown_or_unverifiable_availability_is_rejected(self):
        self.assertEqual(request_reservation("LIVRO-999").status, "unknown")
        catalog = {"LIVRO-X": {"title": "Fictício", "available": None}}
        self.assertEqual(request_reservation("LIVRO-X", catalog).status, "unknown")

    def test_blank_input_is_invalid(self):
        self.assertEqual(request_reservation("  ").status, "invalid")


if __name__ == "__main__":
    unittest.main()
