#!/usr/bin/env python3
"""Demonstração de pedidos de reserva para uma biblioteca fictícia."""
from __future__ import annotations

import argparse
import json
import sys
from dataclasses import dataclass

# Catálogo transitório e inteiramente fictício; não representa uma biblioteca real.
CATALOG = {
    "LIVRO-001": {"title": "O Jardim das Ideias", "available": True},
    "LIVRO-002": {"title": "Atlas das Nuvens", "available": False},
}


@dataclass(frozen=True)
class Result:
    status: str
    message: str
    book_id: str | None = None
    title: str | None = None

    def as_dict(self) -> dict[str, str | None]:
        return {"status": self.status, "message": self.message,
                "book_id": self.book_id, "title": self.title}


def request_reservation(book_id: str, catalog: dict[str, dict[str, object]] | None = None) -> Result:
    """Validate a request against an in-memory catalogue; never stores a reservation."""
    books = CATALOG if catalog is None else catalog
    if not isinstance(book_id, str) or not book_id.strip():
        return Result("invalid", "Informe o identificador do livro.")
    key = book_id.strip().upper()
    book = books.get(key)
    if book is None:
        return Result("unknown", "Não foi possível confirmar a disponibilidade deste livro.", key)
    title = str(book.get("title", ""))
    available = book.get("available")
    if not isinstance(available, bool):
        return Result("unknown", "Não foi possível confirmar a disponibilidade deste livro.", key, title)
    if not available:
        return Result("unavailable", "Livro indisponível; nenhum pedido foi registrado.", key, title)
    return Result("accepted", "Pedido aceito nesta demonstração; nenhum dado foi armazenado e isso não confirma uma reserva real.", key, title)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("book_id", nargs="?", help="ID fictício (ex.: LIVRO-001)")
    parser.add_argument("--demo", action="store_true", help="mostra um exemplo sem escrever dados")
    args = parser.parse_args(argv)
    book_id = "LIVRO-001" if args.demo else args.book_id
    if book_id is None:
        parser.error("informe um ID de livro ou use --demo")
    result = request_reservation(book_id)
    print(json.dumps(result.as_dict(), ensure_ascii=False, indent=2))
    return 0 if result.status == "accepted" else 1


if __name__ == "__main__":
    raise SystemExit(main())
