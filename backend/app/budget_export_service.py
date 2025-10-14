from datetime import datetime
from typing import Optional

class BudgetExportService:
    def __init__(self):
        self.export_format = "PDF"
        self.export_status = "pending"
        self.export_date: Optional[datetime] = None
        self.file_path: Optional[str] = None
    
    def validate_budget(self, budget) -> bool:
        # validate budget before export
        return budget.is_complete and budget.validate_budget()
    
    def format_budget(self, budget) -> str:
        # format budget data for export
        data = budget.get_budget_data()
        formatted = f"Budget: {data['title']}\n"
        formatted += f"Total Amount: ${data['total_amount']:.2f}\n"
        formatted += f"Categories:\n"
        for category, amount in data['categories'].items():
            formatted += f"  {category}: ${amount:.2f}\n"
        return formatted
    
    def generate_pdf(self, budget) -> bool:
        # generate pdf file
        if not self.validate_budget(budget):
            return False
        
        self.export_date = datetime.now()
        self.file_path = f"budget_{budget.budget_id}_export.txt"
        
        # write to file
        with open(self.file_path, 'w') as f:
            f.write(self.format_budget(budget))
        
        self.export_status = "completed"
        return True
    
    def trigger_download(self) -> Optional[str]:
        # trigger download of exported file
        if self.export_status == "completed" and self.file_path:
            return self.file_path
        return None
