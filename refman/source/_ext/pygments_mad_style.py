# -- Custom Pygments style ---------------------------------------------------
# Colors of the listings of "A Practical Guide to MAD-NG": keywords in red,
# strings in blue, comments in orange italic, numbers in grey, the rest in black.
from pygments.style import Style
from pygments.token import (Comment, Error, Keyword, Name, Number, Operator,
                            String, Generic, Text)


class MadStyle(Style):
    background_color = '#f8f8f8'
    default_style = ''

    styles = {
        Text:              '#000000',
        Comment:           'italic #e08a00',
        Comment.Preproc:   'noitalic #e08a00',
        Keyword:           '#cc0033',
        Keyword.Constant:  '#cc0033',
        Operator.Word:     '#cc0033',
        String:            '#4070a1',
        String.Escape:     '#4070a1',
        Number:            '#666666',
        Generic.Output:    '#444444',
        Generic.Error:     '#cc0000',
        Error:             '#cc0000',
    }
