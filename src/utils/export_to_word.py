from docx import Document

def export_results_to_word(results, filename):
    doc = Document()
    doc.add_heading('Amazon Laptop Search Results (HP)', 0)
    table = doc.add_table(rows=1, cols=3)
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = 'Title'
    hdr_cells[1].text = 'Price'
    hdr_cells[2].text = 'Rating'
    for item in results:
        row_cells = table.add_row().cells
        row_cells[0].text = item['title']
        row_cells[1].text = item['price']
        row_cells[2].text = item['rating']
    doc.save(filename)