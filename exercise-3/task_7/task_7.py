import markdown
import pdfkit

#Read Markdown
with open("example.md", "r", encoding="utf-8") as f:
    md_file = f.read()

#Convert Markdown to HTML
html_file = markdown.markdown(md_file)

path_wkhtmltopdf = r"C:\Program Files\wkhtmltopdf\bin\wkhtmltopdf.exe"
config = pdfkit.configuration(wkhtmltopdf=path_wkhtmltopdf)

#Convert HTML to PDF
pdfkit.from_string(html_file, "output.pdf", configuration=config)

