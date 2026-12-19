from jinja2 import Environment, FileSystemLoader
from pathlib import Path


def createHTML(path: Path) -> str:
    """
        Creates a HTML document string and adds path directories.
    """
    env = Environment(autoescape=True)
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

def contentOrder(obj: Path) -> tuple[bool, str]:
    """
        returns a tuple contaning:
        - a boolean indicating if the object is not a directory (sorted puts the False ones first)
        - the name of the object itself (sorted in alphabetical order) 
    """
    return (not obj.is_dir(), obj.name.lower()) 
 