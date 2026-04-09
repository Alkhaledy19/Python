from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs


class MazenHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)
        qs = parse_qs(parsed.query)
        choice = qs.get("choice", [""])[0]

        if choice == "1":
            result = "mazen is not that goat"
        elif choice == "2":
            result = "mazen is the real goat"
        else:
            result = "mazen is the goat"

        html = f"""<!doctype html>
<html>
  <head>
    <meta charset="utf-8">
    <title>Mazen</title>
  </head>
  <body>
    <h1>{result}</h1>
    <form method="get">
      <button type="submit" name="choice" value="1">1</button>
      <button type="submit" name="choice" value="2">2</button>
    </form>
  </body>
</html>"""

        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(html.encode("utf-8"))))
        self.end_headers()
        self.wfile.write(html.encode("utf-8"))


def run(server_class=HTTPServer, handler_class=MazenHandler):
    server_address = ("", 8000)
    httpd = server_class(server_address, handler_class)
    print("Serving on http://localhost:8000")
    httpd.serve_forever()


if __name__ == "__main__":
    run()

