from pathlib import Path
import re


SRC = Path(r"c:\Users\Admin\Downloads\Electro-Bootstrap-1.0.0\Electro-Bootstrap-1.0.0")
TEMPLATE_DST = Path(r"c:\WebProjectsMyFirstPag\templates\pages")


def transform_template(content: str) -> str:
    content = "{% load static %}\n" + content

    for attr in ("src", "href", "data-src"):
        for folder in ("css", "js", "img", "lib"):
            pattern = rf'{attr}="{folder}/([^"]+)"'
            replacement = rf'{attr}="{{% static \'electro/{folder}/\1\' %}}"'
            content = re.sub(pattern, replacement, content)

    link_map = {
        'href="index.html"': 'href="{% url \'pages:home\' %}"',
        'href="shop.html"': 'href="{% url \'pages:shop\' %}"',
        'href="single.html"': 'href="{% url \'pages:single\' %}"',
        'href="bestseller.html"': 'href="{% url \'pages:bestseller\' %}"',
        'href="cart.html"': 'href="{% url \'pages:cart\' %}"',
        'href="cheackout.html"': 'href="{% url \'pages:checkout\' %}"',
        'href="contact.html"': 'href="{% url \'pages:contact\' %}"',
        'href="404.html"': 'href="{% url \'pages:page404\' %}"',
    }
    for old, new in link_map.items():
        content = content.replace(old, new)

    return content


def main() -> None:
    TEMPLATE_DST.mkdir(parents=True, exist_ok=True)
    file_map = {
        "index.html": "home.html",
        "shop.html": "shop.html",
        "single.html": "single.html",
        "bestseller.html": "bestseller.html",
        "cart.html": "cart.html",
        "cheackout.html": "checkout.html",
        "contact.html": "contact.html",
        "404.html": "electro_404.html",
    }

    for src_name, dst_name in file_map.items():
        source_text = (SRC / src_name).read_text(encoding="utf-8", errors="ignore")
        transformed = transform_template(source_text)
        (TEMPLATE_DST / dst_name).write_text(transformed, encoding="utf-8")

    print("Electro templates transformed")


if __name__ == "__main__":
    main()
