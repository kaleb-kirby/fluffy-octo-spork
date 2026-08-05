import os
from block_markdown import markdown_to_html_node
from title import extract_title


def generate_page(
    from_path: str, template_path: str, dest_path: str, basepath: str = "/"
) -> None:
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")

    with open(from_path, "r", encoding="utf-8") as f:
        markdown_content = f.read()

    with open(template_path, "r", encoding="utf-8") as f:
        template_content = f.read()

    node = markdown_to_html_node(markdown_content)
    html_string = node.to_html()

    title = extract_title(markdown_content)

    full_html = template_content.replace("{{ Title }}", title).replace(
        "{{ Content }}", html_string
    )

    # Replace root-relative links and asset paths with configured basepath
    full_html = full_html.replace('href="/', f'href="{basepath}')
    full_html = full_html.replace('src="/', f'src="{basepath}')

    dest_dir = os.path.dirname(dest_path)
    if dest_dir != "":
        os.makedirs(dest_dir, exist_ok=True)

    with open(dest_path, "w", encoding="utf-8") as f:
        f.write(full_html)


def generate_pages_recursive(
    dir_path_content: str, template_path: str, dest_dir_path: str, basepath: str = "/"
) -> None:
    for item in os.listdir(dir_path_content):
        from_path = os.path.join(dir_path_content, item)
        to_path = os.path.join(dest_dir_path, item)

        if os.path.isfile(from_path):
            if item.endswith(".md"):
                dest_file_path = to_path[:-3] + ".html"
                generate_page(from_path, template_path, dest_file_path, basepath)
        else:
            generate_pages_recursive(from_path, template_path, to_path, basepath)