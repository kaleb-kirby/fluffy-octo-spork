import sys
from copystatic import copy_static_to_public
from genpage import generate_pages_recursive


def main():
    basepath = "/"
    if len(sys.argv) > 1:
        basepath = sys.argv[1]

    # Ensure trailing slash normalization if needed, or pass directly
    copy_static_to_public("static", "docs")
    generate_pages_recursive("content", "template.html", "docs", basepath)


if __name__ == "__main__":
    main()