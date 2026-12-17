#!/usr/bin/python3
# 17/12/2026

# TODO: create HTML object or use external module


# python -m http.server 8000
# http://192.168.1.8:8000/


from http.server import HTTPServer, BaseHTTPRequestHandler
from pathlib import Path, PurePath
#from dominate.tags import ul, ol, li
#from keyboard import is_pressed


HOST = "192.168.1.8"
PORT = 8000
#INDEX_PATH = "FileSharing/Webpage/index.html"
SERVER_PATH = "/mnt/shared/Condivisi/Server"


def getIndex(src: str) -> str:
    """
        Returns the text content of a webpage.

        Default encoding: utf-8
        
        Does not handle the encoding (for now). 
    """
    html = open(src)
    return html.read()


def createHTML(path: Path) -> str:
    # TODO: refactor createHTML (maybe in the future)
    """
        Creates a HTML document string and adds path directories
    """

    print("HTMl")
    html = "<html>"
    head = "<head></head>"
    body = "<body><h1>Index</h1>"
    body += "<ul>"
    directories = [path for path in path.iterdir()]
    for dir in directories:
        dir = PurePath(dir).parts[-1]
        body += "<li>" + str(dir) + "</li>"
    body += "</ul>"
    body += "</body>"
    html += head + body
    html += "</html>"
    print(html)
    return html


class Server(BaseHTTPRequestHandler):
    """
        Handler for HTTP/1.0 requests.
    """

    # defining the BaseHTTPRequestHandler GET method
    def do_GET(self) -> None:
        # TODO: add do_GET conditions for specific folders (match-case?)
        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()

        #self.wfile.write(bytes(getIndex(INDEX_PATH), "utf-8")) # write vuole dei bytes, non stringhe
        self.wfile.write(bytes(createHTML(serverPath), "utf-8")) # write vuole dei bytes, non stringhe


def main() -> int:
    SERVER = HTTPServer((HOST, PORT), Server)
    print(f"Server started at port {PORT}")

    #getIndex(INDEX_SRC)
    SERVER.serve_forever()

    SERVER.server_close()
    print("Server ended.")
    return 0


serverPath = Path(SERVER_PATH)


if __name__ == "__main__":
    print(f"Exit code: {main()}")
