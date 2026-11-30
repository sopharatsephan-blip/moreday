from pypdf import PdfReader

reader = PdfReader('d:/Moreday/docs/5kwh-brochure.pdf')
page = reader.pages[0]

def visitor_body(text, cm, tm, fontDict, fontSize):
    if "MOREDAY" in text.upper():
        print(f"Text: '{text}', Font: {fontDict}, Size: {fontSize}, Pos: {tm}")

page.extract_text(visitor_text=visitor_body)

