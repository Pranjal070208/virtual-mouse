from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

# The extracted text content
extracted_text = """==================================================
Page 1
==================================================
86 EXTRACTS AND EXERCI!

(@) THE CHOICE OF WORDS

It will be noticed that some poetry requires to be said quickly,
while other poetry loses all its beauty and all its meaning unless said
slowly. There are examples of both in this poem. You cannot
read this passage slowly:
Then quickly rose Sir Bedivere, and ran
And, leaping down the ridges lightly, plunged
'Among the bulrush-beds, and clutch'd the sword,
'And strongly wheel'd and threw it

Neither can you read this quickly:
Long stood Sir Bedivero
Revolving many memories, till the hull

Looked one black dot against the verge of dawn,
And on the mere the wailing died away.

Find two similar examples, one of 'fast time,' and the other of
slow time,' and notice in each case how well the time suits the
meaning.

(E) ADDITIONAL EXERCISES

(i) Mat are "greaves and euisses "? Get a picture showing a
knight in armour and make a sketch from it.

(ii) Notice how appropriate the hissing sound is in the lines:

The sea-wind sang
Shrill, chill, with flakes of foam.

Try to find a similar instance for yourself in any book of poetry
you have.

(iii) Write a description of the "island-valley of Avilion," and
say what you imagine happened to Arthur there.

(iv) What were Sir Bedivere's excuses for disobeying the dying
king? Were they reasonable? What would you have done in Sir
Bedivere's place?
(v) The winter moon, Brightening the skirts of a long
cloud, ran forth And sparkled keen with frost
against the hilt,

==================================================
Page 2
=================================================="""

# I'll show you a shorter version first to demonstrate the concept
# Due to length limits, I'll create a function that you can use with your full text

def convert_text_to_docx(text_content, output_file="output_document.docx"):
    """
    Convert extracted text to DOCX with page breaks.
    
    Args:
        text_content: String containing the extracted text with page markers
        output_file: Output DOCX filename
    """
    doc = Document()
    
    # Set default margins
    sections = doc.sections
    for section in sections:
        section.top_margin = Inches(1)
        section.bottom_margin = Inches(1)
        section.left_margin = Inches(1)
        section.right_margin = Inches(1)
    
    # Split by page separator
    separator = "=" * 50
    pages = text_content.split(separator)
    
    page_num = 0
    
    for i, page in enumerate(pages):
        page = page.strip()
        
        if not page:
            continue
        
        lines = page.split('\n')
        
        # Check for page number
        if lines and lines[0].strip().startswith('Page '):
            page_num += 1
            # Skip the "Page X" line and process the rest
            content_lines = lines[1:]
        else:
            content_lines = lines
        
        # Join and clean content
        page_content = '\n'.join(content_lines).strip()
        
        if not page_content:
            continue
        
        # Add content to document
        paragraphs = page_content.split('\n\n')
        
        for para_text in paragraphs:
            para_text = para_text.strip()
            if para_text:
                p = doc.add_paragraph(para_text)
                
                # Format the paragraph
                for run in p.runs:
                    run.font.name = 'Times New Roman'
                    run.font.size = Pt(11)
        
        # Add page break after each page (except the last)
        # Count remaining non-empty pages
        remaining = [pg for pg in pages[i+1:] if pg.strip()]
        if remaining:
            doc.add_page_break()
    
    # Save document
    doc.save(output_file)
    print(f"✓ Document created: {output_file}")
    print(f"✓ Total pages processed: {page_num}")
    return output_file


# For the FULL conversion, save your text to a file and use this:
def convert_from_file(input_file, output_file="converted_output.docx"):
    """
    Read from text file and convert to DOCX.
    """
    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        return convert_text_to_docx(content, output_file)
    
    except FileNotFoundError:
        print(f"Error: File '{input_file}' not found!")
        return None
    except Exception as e:
        print(f"Error: {str(e)}")
        return None


# Usage examples:
if __name__ == "__main__":
    print("DOCX Converter Ready!")
    print("\nOption 1: Convert from your extracted_text.txt file:")
    print("  >>> convert_from_file('extracted_text.txt', 'my_document.docx')")
    
    # Example with sample text (uncomment to test)
    # convert_text_to_docx(extracted_text, "sample_output.docx")
    
    # For your actual file:
    convert_from_file('extracted_text.txt', 'converted_book.docx')