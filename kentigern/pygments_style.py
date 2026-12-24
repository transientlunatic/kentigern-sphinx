"""
Pygments style built from the Kentigern design tokens.

Colours are CSS custom properties rather than hex values, so one style follows
the light/dark toggle.  It is therefore only useful for HTML output; the LaTeX
builder uses ``pygments_style`` from ``conf.py``, not this one.
"""
from pygments.style import Style
from pygments.token import (
    Comment, Error, Generic, Keyword, Literal, Name, Number, Operator,
    Punctuation, String, Token,
)

INK = "var(--ink)"
MUTED = "var(--ink-muted)"
PRIMARY = "var(--primary)"
SECONDARY = "var(--secondary)"
INDIGO = "var(--indigo)"


class KentigernStyle(Style):
    name = "kentigern"

    background_color = "var(--surface-raised)"
    highlight_color = "var(--surface)"
    line_number_color = MUTED
    line_number_special_color = INK
    line_number_special_background_color = "transparent"

    styles = {
        Token: INK,
        Comment: "italic " + MUTED,
        Comment.Preproc: "noitalic " + INDIGO,
        Keyword: PRIMARY,
        Keyword.Constant: INDIGO,
        Operator: INK,
        Operator.Word: PRIMARY,
        Punctuation: INK,
        Name: INK,
        Name.Function: "bold",
        Name.Class: "bold",
        Name.Tag: PRIMARY,
        Name.Builtin: PRIMARY,
        Name.Builtin.Pseudo: INDIGO,
        Name.Constant: INDIGO,
        Name.Decorator: INDIGO,
        Name.Entity: INDIGO,
        Name.Exception: SECONDARY,
        Number: INDIGO,
        Literal: INDIGO,
        String: SECONDARY,
        String.Doc: "italic " + MUTED,
        String.Escape: INDIGO,
        String.Interpol: INDIGO,
        Generic.Heading: "bold",
        Generic.Subheading: "bold",
        Generic.Emph: "italic",
        Generic.Strong: "bold",
        Generic.Deleted: SECONDARY,
        Generic.Inserted: "var(--viz-good)",
        Generic.Error: SECONDARY,
        Generic.Traceback: SECONDARY,
        Generic.Prompt: MUTED,
        Generic.Output: MUTED,
        Error: SECONDARY,
    }
