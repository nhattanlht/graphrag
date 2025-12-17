import pdfplumber
import os
import re

# Cấu hình đường dẫn
SOURCE_FOLDER = 'raw_pdfs'  # Nơi chứa file PDF
OUTPUT_FOLDER = 'input'     # Nơi GraphRAG sẽ đọc dữ liệu

# Tạo thư mục output nếu chưa có
if not os.path.exists(OUTPUT_FOLDER):
    os.makedirs(OUTPUT_FOLDER)

def clean_text(text):
    """Làm sạch văn bản, xóa khoảng trắng thừa"""
    if not text: return ""
    # Xóa các ký tự lạ, giữ lại tiếng Việt và dấu câu cơ bản
    text = re.sub(r'\s+', ' ', text).strip()
    return text

def pdf_to_text(pdf_path, txt_path):
    full_text = ""
    try:
        with pdfplumber.open(pdf_path) as pdf:
            for page in pdf.pages:
                text = page.extract_text()
                if text:
                    full_text += text + "\n"
        
        # Xử lý hậu kỳ (quan trọng cho GraphRAG)
        # Thêm metadata giả lập nếu trong PDF thiếu tiêu đề rõ ràng
        filename = os.path.basename(pdf_path).replace('.pdf', '')
        header = f"TÀI LIỆU MÔN HỌC: {filename}\n"
        header += "=" * 20 + "\n"
        
        final_content = header + clean_text(full_text)
        
        # Lưu file
        with open(txt_path, 'w', encoding='utf-8') as f:
            f.write(final_content)
            
        print(f"Đã chuyển: {filename}")
        
    except Exception as e:
        print(f"Lỗi file {pdf_path}: {e}")

# Chạy vòng lặp quét tất cả file
print("Bắt đầu chuyển đổi PDF sang Text...")
for filename in os.listdir(SOURCE_FOLDER):
    if filename.endswith('.pdf'):
        pdf_path = os.path.join(SOURCE_FOLDER, filename)
        txt_path = os.path.join(OUTPUT_FOLDER, filename.replace('.pdf', '.txt'))
        pdf_to_text(pdf_path, txt_path)

print(" Hoàn tất! Kiểm tra thư mục 'input'.")