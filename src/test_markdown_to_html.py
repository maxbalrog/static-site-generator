import unittest

from markdown_to_html import markdown_to_html_node


class TestMarkdownToBlocks(unittest.TestCase):
    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )


    def test_codeblock(self):
        md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
        )

    def test_headings(self):
        md = """
# Heading 1

## Heading 2

### Heading 3

#### Heading 4

##### Heading 5

###### Heading 6
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><h1>Heading 1</h1><h2>Heading 2</h2><h3>Heading 3</h3><h4>Heading 4</h4><h5>Heading 5</h5><h6>Heading 6</h6></div>",
        )

    def test_lists(self):
        md = """
- Item 1 `code`
- Item 2 **bold**
- Item 3 _italic_

1. Item 1
2. Item 2
3. Item 3
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            (
                "<div><ul><li>Item 1 <code>code</code></li><li>Item 2 <b>bold</b></li><li>Item 3 <i>italic</i></li></ul>"
                "<ol><li>Item 1</li><li>Item 2</li><li>Item 3</li></ol></div>"
            ),
        )

    def test_quote(self):
        md = """
> This is multiline quote
> See
> It's here again
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            (
                "<div><blockquote>This is multiline quote\nSee\nIt's here again</blockquote></div>"
            ),
        )

    def test_paragraph_with_link_and_image(self):
        md = """
Well, here is an image ![image1](https://i.imgur.com/hallo.png).
And here we have a link [link](https://i.imgur.com).
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            (
                '<div><p>Well, here is an image <img src="https://i.imgur.com/hallo.png" alt="image1"></img>. '
                'And here we have a link <a href="https://i.imgur.com">link</a>.</p></div>'
            ),
        )
