from markdown_pdf import MarkdownPdf, Section


pdf = MarkdownPdf()


with open(
    "report.md",
    "r",
    encoding="utf-8"
) as file:
    content = file.read()


pdf.add_section(
    Section(content)
)


pdf.save(
    "report.pdf"
)


print("PDF created successfully")