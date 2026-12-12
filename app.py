#!/usr/bin/env python3
"""Aplicação demonstrativa local. Não persiste nem envia dados."""
from datetime import date
from html import escape
from socket import timeout as SocketTimeout
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs

SERVICES = {"revisao", "manutencao", "outro"}


def validate_booking(form, today=None):
    """Valida um pedido sintético; retorna (valores, erros) sem efeitos colaterais."""
    today = today or date.today()
    name = (form.get("name") or "").strip()
    service = (form.get("service") or "").strip()
    raw_date = (form.get("date") or "").strip()
    errors = {}
    if not name:
        errors["name"] = "Informe um nome para o exemplo."
    elif len(name) > 80:
        errors["name"] = "Use até 80 caracteres."
    if service not in SERVICES:
        errors["service"] = "Escolha um serviço da lista."
    try:
        booking_date = date.fromisoformat(raw_date)
        if booking_date < today:
            errors["date"] = "Escolha hoje ou uma data futura."
    except ValueError:
        errors["date"] = "Informe uma data válida."
        booking_date = None
    return {"name": name, "service": service, "date": booking_date}, errors


def page(message="", error=False, values=None, errors=None):
    values, errors = values or {}, errors or {}
    msg = f'<p role="alert" class="{"error" if error else "success"}">{escape(message)}</p>' if message else ""
    def field_error(key):
        return f'<small id="{key}-error" class="error">{escape(errors[key])}</small>' if key in errors else ""
    name = escape(values.get("name", ""), quote=True)
    selected_date = escape(values.get("date", ""), quote=True)
    selected_service = values.get("service", "")
    options = "".join(
        f'<option value="{key}"{" selected" if selected_service == key else ""}>{label}</option>'
        for key, label in (("", "Selecione"), ("revisao", "Revisão"), ("manutencao", "Manutenção"), ("outro", "Outro"))
    )
    return f'''<!doctype html><html lang="pt-BR"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Pedido de horário — demonstração</title><style>body{{font:1rem system-ui;max-width:42rem;margin:2rem auto;padding:0 1rem;color:#17212b}}label{{display:block;margin:1rem 0 .3rem}}input,select,button{{font:inherit;padding:.5rem;max-width:100%}}.error{{color:#a11}}.success{{color:#064}}:focus{{outline:3px solid #2674c8}}</style>
<main><h1>Pedido de horário</h1><p>Demonstração local com dados fictícios. Nada é salvo ou enviado.</p>{msg}
<form method="post"><label for="name">Nome fictício</label><input id="name" name="name" required maxlength="80" value="{name}" aria-describedby="name-error">{field_error('name')}
<label for="date">Data desejada</label><input id="date" name="date" type="date" required value="{selected_date}" aria-describedby="date-error">{field_error('date')}
<label for="service">Serviço</label><select id="service" name="service" required aria-describedby="service-error">{options}</select>{field_error('service')}
<p><button type="submit">Validar pedido</button></p></form></main></html>'''


def handle_submission(encoded_form):
    """Aplica o fluxo POST sem servidor, para teste local determinístico."""
    form = parse_qs(encoded_form.decode("utf-8", "replace"), keep_blank_values=True)
    data, errors = validate_booking({key: form.get(key, [""])[0] for key in ("name", "date", "service")})
    values = {"name": data["name"], "date": form.get("date", [""])[0], "service": data["service"]}
    if errors:
        return 400, page("Revise os campos indicados.", True, values, errors)
    return 200, page(f"Pedido de demonstração validado para {data['name']} em {data['date'].isoformat()}.")


def parse_content_length(headers):
    """Retorna tamanho válido e limitado; recusa ausência ou valores ambíguos."""
    values = headers.get_all("Content-Length", [])
    if len(values) != 1 or headers.get("Transfer-Encoding") is not None:
        return None
    value = values[0]
    if not value.isascii() or not value.isdecimal() or len(value) > 5:
        return None
    return int(value)


class Handler(BaseHTTPRequestHandler):
    def setup(self):
        super().setup()
        self.connection.settimeout(5)

    def do_GET(self):
        self.respond(200, page())

    def do_POST(self):
        if self.path != "/":
            self.respond(404, page("Página não encontrada.", True))
            return
        length = parse_content_length(self.headers)
        if length is None:
            self.close_connection = True
            self.respond(400, page("Tamanho do envio inválido.", True))
            return
        if length > 4096:
            self.close_connection = True
            self.respond(413, page("Envio maior que o limite da demonstração.", True))
            return
        try:
            encoded = self.rfile.read(length)
        except SocketTimeout:
            self.close_connection = True
            self.respond(408, page("Tempo de envio esgotado.", True))
            return
        if len(encoded) != length:
            self.close_connection = True
            return
        status, body = handle_submission(encoded)
        self.respond(status, body)

    def respond(self, status, body):
        payload = body.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Security-Policy", "default-src 'none'; style-src 'unsafe-inline'; form-action 'self'; base-uri 'none'; frame-ancestors 'none'")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)

    def log_message(self, _format, *args):
        # Evita registrar entradas do formulário no terminal.
        return


def main():
    server = HTTPServer(("127.0.0.1", 4178), Handler)
    print("Demonstração disponível em http://127.0.0.1:4178/ (Ctrl+C para encerrar)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
