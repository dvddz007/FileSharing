#!/usr/bin/python3
# 18/12/2026


# TODO: distinguish files and folders
# TODO: downloading implementation

# python -m http.server 8000
# http://192.168.1.8:8000/


from http.server import HTTPServer, BaseHTTPRequestHandler
from pathlib import Path
import jinja2
#from keyboard import is_pressed


HOST = "192.168.1.8"
PORT = 8000
#INDEX_PATH = "FileSharing/Webpage/index.html"
SERVER_PATH = "/mnt/shared/Condivisi/Server/"
ROOT = Path(SERVER_PATH).resolve() # makes the path abolute


def createHTML(path: Path) -> str:
    """
        Creates a HTML document string and adds path directories.
    """
    env = jinja2.Environment(autoescape=True)
    # autoescape avoids interpreting text as code and transforms it to special characters
    template = env.from_string("""
    <html>
        <head></head>
        <body>
            <h1>Content of /{{ title }}</h1>
            <ol>
                {% for obj in objects %}
                    <li>{{ obj.name }}</li>
                {% endfor %}
            </ol>
        </body>
    </html>
    """)
    title = path.name
    directories = path.iterdir()
    return template.render(
        title=title,
        objects=directories
    )


class Server(BaseHTTPRequestHandler):
    """
        Handler for HTTP/1.1 requests.
    """

    ERROR_PAGE = "<html><head></head><body><h1>This page does not exist</h1></body></html>"

    # defining the BaseHTTPRequestHandler GET method
    def do_GET(self) -> None:
        if self.path == "/":
            path = ROOT
        else:
            path = (ROOT / self.path.lstrip("/")).resolve()

        # rejects paths that are outside of ROOT folder, such as ROOT/../../
        if not path.is_relative_to(ROOT):
            self.send_response(403)
            self.end_headers()
            return
        
        print(f"{path = }")
        if not path.exists():
            self.send_response(404)
            self.send_header("Content-type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(self.ERROR_PAGE.encode("utf-8"))
            return

        self.send_response(200) 
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        #self.wfile.write(bytes(getIndex(INDEX_PATH), "utf-8")) # write vuole dei bytes, non stringhe
        self.wfile.write(createHTML(path).encode("utf-8")) # write vuole dei bytes, non stringhe
        return

def main() -> int:
    SERVER = HTTPServer((HOST, PORT), Server)
    print(f"Server started at port {PORT}")

    #getIndex(INDEX_SRC)
    SERVER.serve_forever()

    #SERVER.server_close()
    #print("Server ended.")
    return 0


if __name__ == "__main__":
    print(f"Exit code: {main()}")
