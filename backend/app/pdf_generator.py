from datetime import datetime

class PDFGenerator:
    def __init__(self):
        self.font_style = "Arial"
        self.page_size = "A4"
        self.file_name = ""
    
    def create_document(self, title: str) -> bool:
        # create new document
        self.file_name = f"{title}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        return True
    
    def add_content(self, content: str) -> bool:
        # add content to document
        try:
            with open(self.file_name, 'a') as f:
                f.write(content + "\n")
            return True
        except:
            return False
    
    def save_file(self) -> bool:
        # save the file
        return True
    
    def return_file(self) -> str:
        # return file path
        return self.file_name
