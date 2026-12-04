# Marriage-market references

This folder contains the bibliography supplied for the marriage-market project in two convenient forms:

- `marriage_market_references.bib` — BibTeX entries for papers and books.
- `build_marriage_market_references.py` — Python script that generates a print-ready PDF, `marriage_market_references.pdf`.

## Generate the PDF

From the repository root:

```bash
python -m pip install reportlab
python references/build_marriage_market_references.py
```

The generated PDF is saved next to the script. It includes a Google Scholar discovery link for each entry. These search links are not authoritative citations; verify bibliographic details against journal, publisher, university, or repository records before citing.

The entries are transcribed from the supplied list and have not all been independently verified. Some items include explicit verification notes. In particular, check the exact title/authors/publication status for working papers and the 2026 preprint, and ensure the cited source actually supports the claim for which it is used.
