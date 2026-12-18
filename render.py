"""Optional print version, run from this directory."""

from pathlib import Path
from subprocess import run

files = "statement sheets balance defects sizes checks".split()
src = [Path(f + ".md").read_text() for f in files]
run(
    [
        "pandoc",
        "-f",
        "markdown",
        "-o",
        "proof.pdf",
        "-H",
        "layout.tex",
        "-V",
        "geometry:margin=20mm",
        "-V",
        "papersize:a4",
        "-V",
        "fontsize=11pt",
        "-V",
        "colorlinks=true",
        "-V",
        "fontfamily:newtxtext",
    ],
    input="\n\n\\clearpage\n\n".join(src),
    text=True,
    check=True,
)
