#!/usr/bin/python3
# 17/12/2026


# TODO: 

# python -m http.server 8000
# http://192.168.1.8:8000/


from http.server import HTTPServer, BaseHTTPRequestHandler
from pathlib import Path, PurePath
import jinja2
#from keyboard import is_pressed


HOST = "192.168.1.8"
PORT = 8000
#INDEX_PATH = "FileSharing/Webpage/index.html"
SERVER_PATH = "/mnt/shared/Condivisi/Server/"


def getIndex(src: str) -> str:
    """
        Returns the text content of a webpage.

        Default encoding: utf-8
        
        Does not handle the encoding (for now). 
    """
    html = open(src)
    return html.read()


def createHTML(path: Path) -> str:
    """
        Creates a HTML document string and adds path directories
    """
    env = jinja2.Environment()
    template = env.from_string("""
        <html>
            <head></head>
            <body>
                <h1>{{ title }}</h1>
                {% if list_type == "ol" %}
                <ol>
                {% else %}
                <ul>
                {% endif %}
                {% for obj in objects %}
                <li>{{ obj.name }}</li>
                {% endfor %}

                {% if list_type == "ol" %}
                </ol>
                {% else %}
                </ul>
                {% endif %}
            </body>
        </html>
    """)
    title = "Test titolo"
    list_type = "ol"
    objects = path.iterdir()
    return template.render(
        title=title,
        list_type=list_type,
        objects=objects
    )
    html = "<html>"
    head = "<head></head>"
    body = "<body>"
    str_path = str(path)
    print(str_path)
    if str_path.split("/")[-1] == "Server":
        body += "<h1>Index</h1>"
    else:
        body += f"<h1>{str_path.split("/")[-1]}'s content</h1>"
    body += "<ul>"
    directories = [path for path in path.iterdir()]
    for obj in directories:
        obj = PurePath(obj).parts[-1]
        body += "<li>" + str(obj) + "</li>"
    body += "</ul>"
    body += "</body>"
    html += head + body
    html += "</html>"
    print(f"{html = }")
    return html


class Server(BaseHTTPRequestHandler):
    """
        Handler for HTTP/1.1 requests.
    """

    ERROR_PAGE = "<html><head></head><body><h1>This page does not exist</h1></body></html>"

    # defining the BaseHTTPRequestHandler GET method
    def do_GET(self) -> None:
        print(f"{self.path = }")
        if self.path == "/":
            path = Path(SERVER_PATH)
        else:
            path = Path(SERVER_PATH + self.path)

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


serverPath = Path(SERVER_PATH)


if __name__ == "__main__":
    print(f"Exit code: {main()}")
