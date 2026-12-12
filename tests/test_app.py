import unittest
from datetime import date
from email.message import Message

from app import handle_submission, page, parse_content_length, validate_booking


class BookingRulesTests(unittest.TestCase):
    def test_accepts_complete_future_booking(self):
        data, errors = validate_booking(
            {"name": "Pessoa Exemplo", "date": "2030-02-03", "service": "revisao"},
            today=date(2030, 2, 1),
        )
        self.assertEqual(errors, {})
        self.assertEqual(data["date"], date(2030, 2, 3))

    def test_rejects_missing_name_invalid_date_and_unknown_service(self):
        _, errors = validate_booking(
            {"name": " ", "date": "amanhã", "service": "admin"}, today=date(2030, 2, 1)
        )
        self.assertEqual(set(errors), {"name", "date", "service"})

    def test_rejects_past_date_and_oversized_name(self):
        _, errors = validate_booking(
            {"name": "x" * 81, "date": "2030-01-31", "service": "outro"},
            today=date(2030, 2, 1),
        )
        self.assertEqual(set(errors), {"name", "date"})


class HttpLengthTests(unittest.TestCase):
    def test_valid_length(self):
        headers = Message()
        headers["Content-Length"] = "42"
        self.assertEqual(parse_content_length(headers), 42)

    def test_missing_or_invalid_length_is_rejected(self):
        self.assertIsNone(parse_content_length(Message()))
        for value in ("-1", "abc", ""):
            headers = Message()
            headers["Content-Length"] = value
            self.assertIsNone(parse_content_length(headers))


class LocalFlowTests(unittest.TestCase):
    def test_get_form_has_labeled_inputs(self):
        html = page()
        self.assertIn('id="name"', html)
        self.assertIn('for="date"', html)
        self.assertIn('for="service"', html)

    def test_valid_submission_returns_confirmation_without_storage(self):
        status, html = handle_submission(b"name=Pessoa+Exemplo&date=2030-02-03&service=revisao")
        self.assertEqual(status, 200)
        self.assertIn("Pedido de demonstração validado", html)

    def test_invalid_submission_returns_field_feedback(self):
        status, html = handle_submission(b"name=&date=nope&service=invalid")
        self.assertEqual(status, 400)
        self.assertIn("Revise os campos", html)
        self.assertIn("Informe uma data válida", html)
        self.assertIn("Escolha um serviço", html)

    def test_user_content_is_escaped(self):
        status, html = handle_submission(b"name=Ana+%26+Lia&date=2030-02-03&service=revisao")
        self.assertEqual(status, 200)
        self.assertIn("Ana &amp; Lia", html)


if __name__ == "__main__":
    unittest.main()
