# make: every diagram as SVG, for GitHub's light and dark themes
NAMES = architecture leccap rag agents mouseion
all: $(NAMES:%=%-light.svg) $(NAMES:%=%-dark.svg)
%-light.svg: %.tex style.tex
	pdflatex -interaction=batchmode -halt-on-error -jobname=$*-light $< >/dev/null
	pdftocairo -svg $*-light.pdf $@
%-dark.svg: %.tex style.tex
	pdflatex -interaction=batchmode -halt-on-error -jobname=$*-dark "\def\darkmode{}\input{$<}" >/dev/null
	pdftocairo -svg $*-dark.pdf $@
clean:
	rm -f *.aux *.log *.pdf
