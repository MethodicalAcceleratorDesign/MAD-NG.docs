import sys, os, sphinx_rtd_theme
sys.path.append(os.path.abspath("./_ext")) #Add to path here!

# Configuration file for the Sphinx documentation builder.
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html
from pygments_mad_lexer import MadLexer

from sphinx.highlighting import lexers
lexers['mad'] = MadLexer()

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

master_doc = 'index'
project = 'MAD-NG Reference Manual'
copyright = '2016-2026, Laurent Deniau'
author = 'Laurent Deniau'
version = release = '1.2'

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

primary_domain = "mad" #Use .. default-domain:: c to change to c then .. default-domain:: mad to change back to mad
extensions = [
    "customRoles", 
    "sphinx-mad-domain", 
    ]

source_suffix = {
    '.rst': 'restructuredtext',
}

highlight_language = "mad"
numfig = True
numfig_secnum_depth = 2
# numfig_format - 
# A dictionary mapping 'figure', 'table', 'code-block' and 'section' to strings that are used for format of figure numbers. As a special character, %s will be replaced to figure number.
# Default is to use 'Fig. %s' for 'figure', 'Table %s' for 'table', 'Listing %s' for 'code-block' and 'Section %s' for 'section'.

templates_path = ['_templates']
exclude_patterns = []

# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = 'alabaster'
html_static_path = ['_static']

html_css_files = [
    'css/custom.css',
]

pygments_style = 'pygments_mad_style.MadStyle'

html_theme = 'sphinx_rtd_theme'
# html_theme_path = [sphinx_rtd_theme.get_html_theme_path()]

html_theme_options = {
  'display_version': True,
  'prev_next_buttons_location': 'both'
}


# -- Options for latexpdf output ----------------------------------------------
latex_toplevel_sectioning = 'part'
latex_docclass = {
    'manual': 'cernrep',
    'howto': 'cernrep'
}
latex_elements = {
    'fvset': '\\fvset{fontsize=\\footnotesize}', # code blocks: ~95 columns per line
    'preamble': '''
    \\usepackage{nameref} % For getting chapter name
    \\hypersetup{pdftitle={MAD-NG Reference Manual 1.2}, pdfauthor={Laurent Deniau},
      pdfsubject={MAD-NG Reference Manual},
      pdfkeywords={MAD-NG, Accelerator Beam Physics, Computational Physics},
      bookmarksnumbered=true, bookmarksopen=true, bookmarksopenlevel=1}
    \\makeatletter % sections numbered chapter.section, e.g. 4.7, also in the toc
    \\renewcommand\\thesection{\\thechapter.\\@arabic\\c@section}
    \\renewcommand*\\l@section{\\@dottedtocline{1}{1.5em}{2.8em}}
    \\makeatother
    \\definecolor{madtitle}{RGB}{200,70,10} % titles, as the orange of the Practical Guide
    \\makeatletter % space in the captions of the figures and tables
    \\renewcommand{\\fnum@figure}{\\figurename~\\thefigure}
    \\renewcommand{\\fnum@table}{\\tablename~\\thetable}
    \\makeatother
    
    \\renewcommand\sphinxtableofcontentshook{}
    \\addto\\captionsenglish{\\renewcommand{\\contentsname}{Table of contents}}

    %table spacing
    %\\setlength{\\tabcolsep}{10pt} % Default value: 6pt
    %\\renewcommand{\\arraystretch}{1.5} % Default value: 1

    %Change the title formats
    \\titleformat{\\chapter      }{\\normalfont\\LARGE\\bfseries\\color{madtitle}}{Chapter \\thechapter. }{1em}{}
    \\titlespacing*{\\chapter}{0pt}{-20pt}{10pt}
    \\titleformat{\\section      }{\\normalfont\\Large\\bfseries\\color{madtitle}}{\\thesection      }{1em}{}
    \\titleformat{\\subsection   }{\\normalfont\\large\\bfseries}{\\thesubsection   }{1em}{}
    \\titleformat{\\subsubsection}{\\normalfont\\large\\bfseries}{\\thesubsubsection}{1em}{}
    
    \\makeatletter
    %Changes headers and footers
    \\fancypagestyle{normal}{ % After page 3 
        \\fancyhf{}
        \\fancyhead[R]{\\thepage}
        \\fancyhead[L]{\\it{\\nouppercase{\\leftmark}}}
        \\renewcommand{\\headrulewidth}{1pt}
        \\renewcommand{\\footrulewidth}{0pt}
    }
    \\fancypagestyle{plain}{ % for up to page 3
        \\fancyhf{}
        \\fancyhead[R]{\\thepage}
    }
    \\makeatother
    ''',
    'fncychap': '',
    'sphinxsetup': "InnerLinkColor={rgb}{0,0.25,0.65}, OuterLinkColor={rgb}{0,0.25,0.65}, "
                   "VerbatimColor={rgb}{0.973,0.973,0.973}, VerbatimBorderColor={rgb}{0.8,0.8,0.8}, "
                   "TitleColor={RGB}{200,70,10}, noteBorderColor={rgb}{0.8,0.8,0.8}, "
                   "hintBorderColor={rgb}{0.8,0.8,0.8}, warningBorderColor={RGB}{200,70,10}",
    'papersize': 'a4paper',
    'tableofcontents': '\\tableofcontents',
    'maketitle': r'''
    \begin{titlepage}
    \centering
    \vspace*{2.5cm}
    {\Huge\bfseries\color{madtitle} Methodical Accelerator Design\\[6pt] Next Generation\par}
    \vspace{1.2cm}
    {\LARGE\bfseries Reference Manual\par}
    \vspace{0.4cm}
    {\Large Release ''' + release + r'''\par}
    \vspace{1.5cm}
    {\large Laurent Deniau\par}
    \vspace{0.2cm}
    {Accelerator Beam Physics, CERN, Meyrin, Switzerland\par}
    \vspace{0.4cm}
    {\today\par}
    \vfill
    \begin{minipage}{0.85\textwidth}
    \small
    \textbf{Abstract}\par\smallskip
    The Methodical Accelerator Design -- Next Generation application is an all-in-one standalone versatile tool for particle accelerator design, modeling, and optimization, and for beam dynamics and optics studies. Its general purpose scripting language is based on the simple yet powerful Lua programming language (with a few extensions) and embeds the state-of-the-art Just-In-Time compiler LuaJIT. Its physics is based on symplectic integration of differential maps made out of GTPSA (Generalized Truncated Power Series Algebra). The physics of the transport maps and the normal form analysis were both strongly inspired by the PTC/FPP library from E. Forest. MAD-NG development started in 2016 by the author as a side project of MAD-X, hence MAD-X users should quickly become familiar with its ecosystem, e.g. lattice definitions.\par\medskip
    \textbf{Keywords}\par\smallskip
    Methodical Accelerator Design; Accelerator beam physics; Scientific computing; JIT compiler; C/C++ and Lua programming.
    \end{minipage}
    \vspace{1cm}

    {\small\texttt{https://github.com/MethodicalAcceleratorDesign/MAD} \qquad \texttt{http://cern.ch/mad}\par}
    \end{titlepage}''',
    'extraclassoptions': "oneside"
}
latex_table_style = ['booktabs']
latex_documents = [(master_doc, 'MAD-NG-refman.tex', project, author, 'manual')] # output MAD-NG-refman.pdf
latex_additional_files = ["latex_additional_files/" + x for x in os.listdir("latex_additional_files/")]

# -- Options for MAN output -------------------------------------------------

man_pages = [
    (master_doc, 'MAD-NG Refence Manual', 'MAD-NG man pages',[author], 1),
    ("sequences", 'Sequence', 'Object man page',[author], 2),
    ("elemfunc", 'Elementary Constants and Functions', 'Elementary Constants and Functions man page',[author], 3),
    #Continually list to get all, could automate this?
]
