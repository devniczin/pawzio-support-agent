"""Intent tests for the Pawzio support agent.

Run with either of:
    python -m unittest
    python -m pytest
"""

import unittest

from main import ANSWERS, FALLBACK, answer_question


class AnswerQuestionTests(unittest.TestCase):
    def assertTopic(self, topic, questions):
        for question in questions:
            with self.subTest(question=question):
                self.assertEqual(answer_question(question), ANSWERS[topic])

    def test_shipping_in_english_and_portuguese(self):
        self.assertTopic(
            "shipping",
            [
                "How much is shipping?",
                "When will my delivery arrive?",
                "Qual é o valor do frete?",
                "Qual é o prazo de entrega?",
            ],
        )

    def test_return_in_english_and_portuguese(self):
        self.assertTopic(
            "return",
            [
                "How do I return this item?",
                "Can I get a refund?",
                "Como faço a devolução?",
                "Quero trocar este produto.",
            ],
        )

    def test_payment_in_english_and_portuguese(self):
        self.assertTopic(
            "payment",
            [
                "Can I pay by credit card?",
                "Which payment methods do you accept?",
                "Posso pagar com cartão de crédito?",
                "Vocês aceitam Pix ou boleto?",
            ],
        )

    def test_tracking_in_english_and_portuguese(self):
        self.assertTopic(
            "track",
            [
                "How can I track my order?",
                "Where is my order?",
                "Como posso rastrear meu pedido?",
                "Onde está meu pedido?",
            ],
        )

    def test_matching_ignores_case_and_accents(self):
        self.assertEqual(
            answer_question("HOW MUCH IS SHIPPING?"), ANSWERS["shipping"]
        )
        self.assertEqual(
            answer_question("Como faco a devolucao?"), ANSWERS["return"]
        )

    def test_unknown_questions_use_fallback(self):
        for question in [
            "Do you sell dog food?",
            "Vocês vendem ração para gatos?",
        ]:
            with self.subTest(question=question):
                self.assertEqual(answer_question(question), FALLBACK)


if __name__ == "__main__":
    unittest.main()
