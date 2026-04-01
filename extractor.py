import fitz
import os

def extract_pdf(file):
    doc = fitz.open(stream=file.read(), filetype="pdf")
    text = ""
    images = []

    os.makedirs("temp_images", exist_ok=True)

    for page_num, page in enumerate(doc):
        text += page.get_text()

        for img_index, img in enumerate(page.get_images(full=True)):
            xref = img[0]
            base_image = doc.extract_image(xref)

            img_path = f"temp_images/{page_num}_{img_index}.png"
            with open(img_path, "wb") as f:
                f.write(base_image["image"])

            images.append(img_path)

    return text, images