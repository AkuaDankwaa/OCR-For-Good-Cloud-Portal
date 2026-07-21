
import gradio as gr
import easyocr
import docx
from PIL import Image
import numpy as np

print("Loading Rock-Solid EasyOCR Pipeline...")
# Initialize the traditional text-reading engine (English language)
reader = easyocr.Reader(['en'])
print("App Ready!")

def read_docx(file_path):
    doc = docx.Document(file_path)
    full_text = [para.text for para in doc.paragraphs]
    return "\n".join(full_text)

def process_assignment(topic, input_image, input_docx):
# 1. Handle Word Doc files (.docx)
    if input_docx is not None:
        text_content = read_docx(input_docx.name)
        return f"--- [WORD DOC DETECTED: {topic.upper()}] ---\n\nRaw Extracted Text:\n{text_content}"

    if input_image is None:
        return "Please upload either a Scanned Image or a Word Document (.docx)."

# 2. Run Pure Text Extraction on the Image
    print("Extracting text line-by-line...")
# Convert image format to something EasyOCR understands natively
    img_np = np.array(input_image)
    results = reader.readtext(img_np, detail=0)

# Join all detected text rows with clear spaces
    extracted_text = " ".join(results) if results else "No clear printed text detected in the image."

# 3. Present formatted assignment report
    report = f"""--- {topic.upper()} OCR EXTRACTION REPORT ---

[Extracted Digital Text]:
{extracted_text}

[Social Impact Context]:
This application extracts text from non-digital media to increase access, transparency, and data preservation across public sectors.
"""
    return report

demo = gr.Interface(
    fn=process_assignment,
    inputs=[
        gr.Dropdown(
            choices=[
                "🏥 Healthcare Access",
                "🌱 Environmental Docs",
                "🎓 Education Equity",
                "📜 Language Preservation"
            ],
            label="Select Assignment Topic Context"
        ),
        gr.Image(label="OPTION A: Upload Scanned Image (OCR Mode)"),
        gr.File(file_types=[".docx"], label="OPTION B: Upload Word Document (Text Mode)")
    ],
    outputs=gr.Textbox(label="Dynamic Assignment Output Report", lines=12),
    title="Cisco NetAcad: All-in-One 'OCR For Good' Platform",
    description="Extract plain text out of documents across four social impact domains."
)

if __name__ == "__main__":
    demo.launch()
