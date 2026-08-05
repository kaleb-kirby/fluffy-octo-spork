import unittest
from block_markdown import (
    BlockType,
    block_to_block_type,
    markdown_to_blocks,
    markdown_to_html_node,
)


class TestBlockMarkdown(unittest.TestCase):
    def test_markdown_to_blocks(self):
        md = """This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )

    def test_markdown_to_blocks_excess_newlines(self):
        md = """This is a heading


This is a paragraph after extra newlines.



- Item 1
- Item 2"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is a heading",
                "This is a paragraph after extra newlines.",
                "- Item 1\n- Item 2",
            ],
        )

    def test_block_to_block_types(self):
        self.assertEqual(block_to_block_type("# Heading 1"), BlockType.HEADING)
        self.assertEqual(block_to_block_type("### Heading 3"), BlockType.HEADING)
        self.assertEqual(
            block_to_block_type("```python\nprint('hello')\n```"), BlockType.CODE
        )
        self.assertEqual(
            block_to_block_type("> Line 1\n> Line 2\n>Line 3"), BlockType.QUOTE
        )
        self.assertEqual(
            block_to_block_type("- Item 1\n- Item 2\n- Item 3"),
            BlockType.UNORDERED_LIST,
        )
        self.assertEqual(
            block_to_block_type("1. First\n2. Second\n3. Third"),
            BlockType.ORDERED_LIST,
        )
        self.assertEqual(
            block_to_block_type("Just a normal paragraph."), BlockType.PARAGRAPH
        )

    def test_block_to_block_type_invalid_ordered_list(self):
        block = "2. First\n3. Second"
        self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

        block2 = "1. First\n3. Third"
        self.assertEqual(block_to_block_type(block2), BlockType.PARAGRAPH)

    def test_paragraphs(self):
        md = """This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )

    def test_codeblock(self):
        md = """```
This is text that _should_ remain
the **same** even with inline stuff
```"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
        )

    def test_headings_and_lists(self):
        md = """# Main Title

## Section 1

- First item with **bold**
- Second item

1. Step one
2. Step two"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><h1>Main Title</h1><h2>Section 1</h2><ul><li>First item with <b>bold</b></li><li>Second item</li></ul><ol><li>Step one</li><li>Step two</li></ol></div>",
        )

    def test_quote_block(self):
        md = """> To be or not to be
> That is the question"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><blockquote>To be or not to be That is the question</blockquote></div>",
        )


if __name__ == "__main__":
    unittest.main()