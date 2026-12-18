#!/usr/bin/python3
# 18/12/2026

# DID: add a ".." link to navigate to the parent directory
# DID: sort directories first, then files, both alphabetically
# TODO: add icons for directories and different file types
# TODO: display file size, extension, and last modified date
# TODO: implement file uploads from the phone using POST requests
# TODO: add a button to create a new directory
# TODO: generate a QR code for the server URL
# TODO: move html and css to a separate file
# TODO: add breadcrumb navigation (last one)

# python -m http.server 8000
# http://192.168.1.8:8000/
# sudo ufw allow 8000/tcp   allows incoming TCP connections on port 8000


from http.server import HTTPServer, BaseHTTPRequestHandler
from pathlib import Path
from urllib.parse import unquote
import jinja2


HOST = "192.168.1.8"
PORT = 8000
#INDEX_PATH = "FileSharing/Webpage/index.html"
SERVER_PATH = "/mnt/shared/Condivisi/Server/"
ROOT = Path(SERVER_PATH).resolve() # makes the path absolute


def createHTML(path: Path) -> str:
    """
        Creates a HTML document string and adds path directories.
    """
    env = jinja2.Environment(autoescape=True)
    # autoescape prevents inserted text from being interpreted as HTML
    # converts special characters into HTML entities (ex: &amp;)
    template = env.from_string("""
    <html>
        <head>
            <link ref="stylesheet" href="/">
            <script scr="/" defer></script>
        </head>
        <body>
            <div><span>{{ currentPath }}</span></div>
            <h1>Content of {{ title }}/</h1>
            {% for obj in objects %}
                {% if obj.is_dir() %}
                <div><span><strong>D</strong> </span><a href="{{ obj.name }}/">{{ obj.name }}</a></div>
                {% elif obj.is_file() %}
                <div><span><strong>F</strong> </span><a href="{{ obj.name }}">{{ obj.name }}</a></div>
                {% else %}
                <div><span><strong>U</strong> </span><a href="{{ obj.name }}">{{ obj.name }}</a></div>
                {% endif %}
            {% endfor %}
            <br>
            <div><span>- </span><a href="../">go back</a></div>
            <div><span>- </span><a href="/">go to root</a></div>
        </body>
    </html>
    """)

    title = path.name
    directories = path.iterdir()
    return template.render(
        currentPath=path,
        title=title,
        objects=sorted(
            directories,
            key=contentOrder
        )
    )

def download(path: Path) -> bytes:
    return path.read_bytes()

def contentOrder(obj: Path) -> tuple[bool, str]:
    """
        returns a tuple contaning:
        - a boolean indicating if the object is not a directory (sorted puts the False ones first)
        - the name of the object itself (sorted in alphabetical order) 
    """
    return (not obj.is_dir(), obj.name.lower()) 
        
class Server(BaseHTTPRequestHandler):
    """
        Handler for HTTP/1.1 requests.
    """

    ERROR_PAGE = "<html><head></head><body><h1>This page does not exist</h1></body></html>"

    # defining the BaseHTTPRequestHandler GET method
    def do_GET(self) -> None:
        request_path = unquote(self.path) # decodes percent characters (ex: %20) to the text equivalent (ex: " ")
        print(f"{request_path = }")
        if (request_path == "/"):
            path = ROOT
        else:
            path = (ROOT / request_path.lstrip("/")).resolve()

        # rejects paths that resolve outside of ROOT folder (paths containing ../..)
        if (not path.is_relative_to(ROOT)):
            self.send_response(403)
            self.end_headers()
            return
        
        print(f"{path = }")
        if (not path.exists()):
            self.send_response(404)
            self.send_header("Content-type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(self.ERROR_PAGE.encode("utf-8"))
            return
        
        print(f"{path.name = }")
        if (path.is_file()):
            print("file")
            self.send_response(200)
            self.send_header("Content-Disposition", f'attachment; filename="{path.name}"')
            self.send_header("Content-type", "application/octet-stream") # generic file type
            self.end_headers()
            self.wfile.write(download(path)) # sends the file bytes to the browser 
            return # avoids creating a page
        
        if (path.is_dir()):
            print("directory")

        self.send_response(200) 
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        #self.wfile.write(bytes(getIndex(INDEX_PATH), "utf-8")) # write vuole dei bytes, non stringhe
        self.wfile.write(createHTML(path).encode("utf-8")) # write vuole dei bytes, non stringhe
        return


def main() -> None:
    print([obj.suffix for obj in ROOT.iterdir()])
    SERVER = HTTPServer((HOST, PORT), Server)
    print(f"Server started at port {PORT}")
    SERVER.serve_forever()


if (__name__ == "__main__"):
    main()
