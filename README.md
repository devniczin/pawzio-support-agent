# Pawzio Support Agent

Python CLI prototype for e-commerce customer support, built for PawzioShop. Keyword-based FAQ matching with fixed replies — not an LLM.

## Overview

Pawzio Support Agent is a starter project for automating common e-commerce customer-support questions. It is being developed in the context of [PawzioShop](https://www.pawzioshop.com), my own live online store, with the goal of helping shoppers get fast answers about shipping, returns, payments, and order tracking — and handing off to a human when the agent is not confident.

## Current status

Early starter implementation. `main.py` currently provides a simple, dependency-free, keyword-based support agent that runs in the terminal. It is the foundation for a future AI-powered version connected to real store data.

Keyword matching now accepts questions in **Portuguese and English (PT/EN)**. The canned replies are still written in English; Portuguese replies are on the roadmap below.

## What it does today

- Answers common questions about shipping, returns/exchanges, payments, and order tracking
- Recognizes topic keywords in Portuguese and English (see the table below)
- Falls back to a human-support message when no topic matches
- Runs with plain Python — no external dependencies

## PT/EN keywords

Matching is a case-insensitive substring check against these keyword groups (examples, not the full lists — see `main.py`):

| Topic | English examples | Portuguese examples |
| --- | --- | --- |
| Shipping | `shipping`, `delivery`, `ship` | `frete`, `entrega`, `envio`, `prazo` |
| Returns | `return`, `refund`, `exchange` | `devolução`, `troca`, `reembolso` |
| Payment | `payment`, `pay`, `card` | `pagamento`, `pix`, `boleto`, `cartão` |
| Tracking | `track`, `tracking`, `where is my order` | `rastreio`, `rastrear`, `onde está meu pedido` |
| Contact | `contact`, `human`, `support` | `contato`, `humano`, `suporte`, `atendente` |

## How to run

```bash
python main.py
```

Then type a question, for example:

```text
How long does shipping take?
Qual o prazo de entrega?
Posso pagar com pix?
Onde está meu pedido?
```

Type `exit` to quit.

## Tests

The test suite currently passes **6/6** tests, covering the PT/EN keyword matching and the fallback behavior.

Run them with:

```bash
python -m pytest -q
```

(`pytest` is only needed to run the tests; the agent itself has no dependencies.)

## Project structure

```text
.
├── .github/       # Repository / CI configuration
├── main.py        # Keyword-based support agent (starter implementation)
├── test_main.py   # Tests for the keyword matching (6/6 passing)
└── README.md
```

## Limitations

Honest limits of the current starter version:

- It is keyword matching, not AI/LLM reasoning — phrasing outside the keyword lists falls back to the human-support message.
- Portuguese keywords are recognized, but the replies are still in English.
- Matching is a plain substring check, so it can misfire (for example, a keyword inside another word) and accented vs. unaccented spellings are not normalized yet.
- Answers are canned text: there is no connection to real PawzioShop products, orders, shipping, or policy data yet.
- It runs only in the terminal — there is no website chat widget or API yet.

## Roadmap

- [ ] Portuguese replies, so PT questions get PT answers
- [ ] Accent-insensitive matching (e.g. `devolucao` matching `devolução`)
- [ ] Connect to real PawzioShop product, shipping, and policy data
- [ ] Add an LLM-powered answer layer with guardrails and human handoff
- [ ] Embeddable website/store chat widget
- [ ] Conversation logging and unanswered-question reports

## Author

Built by [Nicolas Araújo](https://github.com/devniczin) — AI Website Builder & Automation Specialist.

- Website: [pawzioshop.com](https://www.pawzioshop.com)
- Email: [araujosfcontato@gmail.com](mailto:araujosfcontato@gmail.com)
- LinkedIn: [linkedin.com/in/nicolasaraujocc](https://www.linkedin.com/in/nicolasaraujocc/)

## Input / Process / Output

- **Input:** A customer question in Portuguese or English.
- **Process:** Keyword matching for topics such as shipping, returns, payments, tracking, and contact.
- **Output:** A canned support answer, or a fallback message pointing to human support.
Python CLI prototype for e-commerce customer support, built for PawzioShop. Keyword-based FAQ matching — 
