# Building the paper

The paper is `main.tex` and the bibliography is `refs.bib`. Build it with three LaTeX passes and one BibTeX pass:

```sh
pdflatex -interaction=nonstopmode -halt-on-error main.tex
bibtex main
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

The completed repository includes `main.pdf`. The build should have no errors, no undefined references, and no overfull boxes.
