"""Pawzio Support Agent - starter implementation.

A simple, dependency-free keyword-based customer-support agent for
PawzioShop and e-commerce stores. This is the foundation for a future
AI-powered version connected to real store data.
"""

import unicodedata

ANSWERS = {
    "shipping": (
        "Shipping times and costs are shown at checkout before you pay. "
        "If you need an estimate for your region, contact our support team."
    ),
    "return": (
        "You can request a return or exchange by contacting support with "
        "your order number. We will guide you through the process."
    ),
    "payment": (
        "We accept the payment methods shown at checkout. "
        "Your order is confirmed as soon as payment is approved."
    ),
    "track": (
        "After your order ships, you receive a tracking code by email. "
        "Use it to follow your delivery until it arrives."
    ),
}

# English and Portuguese (PT-BR) keywords for each supported topic.
# Keywords are stored without accents; incoming questions are normalized
# the same way, so "devolução" and "devolucao" both match.
KEYWORDS = {
    "shipping": [
        # English
        "shipping",
        "shipping cost",
        "delivery",
        "deliver",
        "ship",
        "postage",
        # Portuguese
        "frete",
        "entrega",
        "entregar",
        "envio",
        "enviar",
        "prazo de entrega",
        "custo de envio",
    ],
    "return": [
        # English
        "return",
        "returns",
        "exchange",
        "refund",
        # Portuguese
        "troca",
        "trocar",
        "devolucao",
        "devolver",
        "reembolso",
        "arrependimento",
    ],
    "payment": [
        # English
        "payment",
        "pay",
        "card",
        "credit card",
        # Portuguese
        "pagamento",
        "pagar",
        "cartao",
        "cartao de credito",
        "boleto",
        "pix",
    ],
    "track": [
        # English
        "track",
        "tracking",
        "order status",
        "where is my order",
        # Portuguese
        "rastreio",
        "rastrear",
        "codigo de rastreio",
        "acompanhar pedido",
        "status do pedido",
        "onde esta meu pedido",
        "pedido",
    ],
}

FALLBACK = (
    "I could not answer that yet. Please contact human support at "
    "araujosfcontato@gmail.com and we will help you."
)


def _normalize(text):
    """Lowercase *text* and strip accents for keyword matching."""
    decomposed = unicodedata.normalize("NFKD", text.lower())
    return "".join(char for char in decomposed if not unicodedata.combining(char))


def answer_question(question):
    """Return a support answer for a customer question."""
    normalized = _normalize(question)
    for topic, keywords in KEYWORDS.items():
        if any(keyword in normalized for keyword in keywords):
            return ANSWERS[topic]
    return FALLBACK


def main():
    print("Pawzio Support Agent - ask about shipping, returns, payments or tracking.")
    print("Type 'exit' to quit.")
    while True:
        try:
            question = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if question.lower() in {"exit", "quit", "sair"}:
            break
        if question:
            print("Agent:", answer_question(question))


if __name__ == "__main__":
    main()
