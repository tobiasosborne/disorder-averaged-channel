"""Assemble the Campaign 7 working notes. Run with python3 reader/build.py.

Requires LuaLaTeX and the fonts already in paper/fonts. The Markdown files
are the mathematical sources. The output is separate from the paper.
"""
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
BASE = HERE.parent
ROOT = BASE.parents[2]
CHAPTERS = [
    ("current-transport", "Current and transport", "The transport criterion for full mass"),
    ("nested-cut", "One Fermi cut", "A common cutoff through all spatial scales"),
    ("cut-fourth", "The fourth moment", "The Gaussian shift and the Hilbert transform"),
    ("fermi-growth", "Logarithmic growth", "The cost of many heights at one cut"),
    ("second-moment", "The plateau criterion", "The local plateau moment and the exceptional set"),
    ("quadratic-clock", "Quadratic windows", "An inverse-square bound at every time origin"),
    ("local-plateau", "The local current", "Weighted filters and the first current estimate"),
    ("finite-time", "Finite times", "Finite observations and descent in height"),
    ("cut-log", "The logarithm", "The logarithm and the resolvent multipliers"),
]
KEYS = {f"{key}.md": n for n, (key, _, _) in enumerate(CHAPTERS, 1)}
EXTERNAL = {
    "../../campaign6/synthesis/HALL.md", "../../REVIEW58.md", "windows.md",
    "energy-length.md", "../../campaign6/proofs/K2.md", "fermi-descent.md",
    "../proofs/CHANNEL.md", "../proofs/HALL.md",
    "../../../../consolidation/audit/PENDING5.md", "two-solutions.md",
}
TOKEN = re.compile(
    r"(\$[^$\n]+\$|\[[^]\n]+\]\([^)]+\)|\*\*.+?\*\*|\*[^*\n]+\*|⟨\d+⟩\d+)"
)
ESCAPE = str.maketrans({c: "\\" + c for c in r"&#%_{}"})


def slug(s):
    s = re.sub(r"\[([^]]+)\]\([^)]+\)", r"\1", s.strip().lower())
    return "".join(c for c in s if c.isalnum() or c in "_- ").replace(" ", "-")


def inline(s):
    """Render the restricted one-line Markdown used in these notes."""
    result = []
    for i, t in enumerate(TOKEN.split(s)):
        if not i % 2:
            if any(c in t for c in "$*") or "](" in t:
                raise ValueError(f"Unparsed inline markup in {s}")
            result.append(t.translate(ESCAPE))
        elif t.startswith("$"):
            result.append(t)
        elif t.startswith("["):
            name, path = t[1:-1].split("](")
            file, _, where = path.partition("#")
            if file in KEYS:
                target = f"ch{KEYS[file]}" + (f"-{where}" if where else "")
                result.append(r"\hyperlink{" + target + "}{" + inline(name) + "}")
            elif file in EXTERNAL:
                result.append(r"\hyperlink{sources}{" + inline(name) + "}")
            else:
                raise ValueError(f"Unknown link {path}")
        elif t.startswith("**"):
            result.append(r"\textbf{" + inline(t[2:-2]) + "}")
        elif t.startswith("*"):
            result.append(r"\emph{" + inline(t[1:-1]) + "}")
        else:
            result.append(r"\(\langle " + t[1:].replace("⟩", r"\rangle ") + r"\)")
    return "".join(result)


def chapter(number, key, short, title):
    source = (BASE / "notes" / f"{key}.md").read_text()
    heading, _, body = source.partition("\n")
    assert heading.startswith("# ")
    out = [rf"\startnote{{{number}}}{{{short}}}{{{heading[2:]}}}{{{key}.md}}"]
    display = None
    previous_text = False
    for line in body.splitlines():
        if line.strip() == "$$":
            if display is None:
                display = []
            else:
                formula = "\n".join(display)
                out.append(r"\begin{equation*}" + "\n" + formula + "\n" + r"\end{equation*}")
                display = None
                previous_text = False
        elif display is not None:
            display.append(line)
        elif not line.strip():
            out.append("")
            previous_text = False
        elif line.startswith("##"):
            marks, text = line.split(" ", 1)
            tag = f"ch{number}-{slug(text)}"
            if tag == "ch2-proof-of-corollary-3":
                out.append(r"\clearpage")
            cmd = "heading" if marks == "##" else "subheading"
            out.append("\\" + cmd + "{" + tag + "}{" + inline(text) + "}")
            previous_text = False
        elif step := re.match(r"^⟨(\d+)⟩(\d+)\. (.*)", line):
            level, n, rest = step.groups()
            out.append(rf"\proofstep{{{level}}}{{{n}}}" + inline(rest))
            previous_text = True
        elif item := re.match(r"^(\d+\.|\*) (.*)", line):
            prefix, rest = item.groups()
            symbol = r"\(\bullet\)" if prefix == "*" else prefix
            out.append(r"\itemline{" + symbol + "}" + inline(rest))
            previous_text = True
        else:
            if line.startswith("**") and previous_text:
                out.append("")
            out.append(inline(line))
            previous_text = True
    assert display is None
    return "\n".join(out)


def build():
    sections = [chapter(i, *spec) for i, spec in enumerate(CHAPTERS, 1)]
    contents = "\n".join(
        rf"\entry{{{i}}}{{{spec[2]}}}" for i, spec in enumerate(CHAPTERS, 1)
    )
    with tempfile.TemporaryDirectory(prefix="c7-reader-") as tmp:
        tmp = Path(tmp)
        (tmp / "fonts").symlink_to(ROOT / "paper" / "fonts", target_is_directory=True)
        for file in ("layout.tex", "guide.tex", "sources.tex"):
            shutil.copyfile(HERE / file, tmp / file)
        (tmp / "notes.tex").write_text("\n\n".join(sections))
        (tmp / "contents.tex").write_text(contents)
        for _ in range(2):
            run = subprocess.run(
                ["lualatex", "-no-shell-escape", "-interaction=nonstopmode",
                 "-halt-on-error", "-file-line-error", "layout.tex"],
                cwd=tmp, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
            )
            if run.returncode:
                print(run.stdout.decode(errors="replace")[-3000:])
                raise SystemExit(run.returncode)
        log = (tmp / "layout.log").read_text(errors="replace")
        for line in log.splitlines():
            if any(flag in line for flag in (
                "Overfull", "Missing character", "undefined", "destinations with",
                "duplicate destination", "has been referenced but does not exist",
            )):
                print(line)
        target = BASE / "reading-copy.pdf"
        shutil.copyfile(tmp / "layout.pdf", target)
        print(f"Wrote {target}")


if __name__ == "__main__":
    build()
