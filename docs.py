from docling.document_converter import DocumentConverter 

source = r"BitProject\OKPD2.pdf"
converter = DocumentConverter()

result = converter.convert(source)
with open('OKPD_conversion_results.txt',  'w', encoding='utf-8') as f:
    f.write("\n\nMarkdown Conversions:\n")
    f.write(result.document.export_to_markdown())