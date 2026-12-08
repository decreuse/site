# Minimal makefile for the Sphinx site.
#
#   make html                     build with Shibuya (default theme)
#   SITE_THEME=furo make html     build with Furo
#   make linkcheck                report dead external links
#   make publish                  rebuild into docs/ for GitHub Pages
#   make deploy                   rebuild and rsync to perso-decreuse

SPHINXOPTS    ?= -q
SPHINXBUILD   ?= sphinx-build
SOURCEDIR     = source
BUILDDIR      = build

.PHONY: help clean publish deploy Makefile

help:
	@$(SPHINXBUILD) -M help "$(SOURCEDIR)" "$(BUILDDIR)" $(SPHINXOPTS) $(O)

clean:
	rm -rf "$(BUILDDIR)"

# Rebuild docs/ in place: that directory is what GitHub Pages serves.
publish:
	@$(SPHINXBUILD) -b html -d "$(BUILDDIR)/doctrees" "$(SOURCEDIR)" "$(BUILDDIR)/html" $(SPHINXOPTS) $(O)
	rsync -a --delete --exclude='.git' "$(BUILDDIR)/html/" docs/
	touch docs/.nojekyll
	@echo "docs/ rebuilt — commit and push to update decreuse.github.io/site/"

deploy:
	@$(SPHINXBUILD) -b html -d "$(BUILDDIR)/doctrees" "$(SOURCEDIR)" "$(BUILDDIR)/html" $(SPHINXOPTS) $(O)
	rsync -avz --delete "$(BUILDDIR)/html/" decreuse@perso-decreuse.lxc.enst.fr:~/www

# Catch-all: route unknown targets to Sphinx.
%: Makefile
	@$(SPHINXBUILD) -M $@ "$(SOURCEDIR)" "$(BUILDDIR)" $(SPHINXOPTS) $(O)
