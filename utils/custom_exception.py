import sys
from typing import Optional

class CustomException(Exception):
    def __init__(self, message:str, error_detail: Optional[Exception] = None):
        self.error_message = self.get_detailed_error_message(message, error_detail)
        super().__init__(self.error_message)

    @staticmethod
    def get_detailed_error_message(message, error_detail):
        _, _, exc_tb = sys.exc_info()
        
        # If no active exception, try to get traceback from error_detail
        if exc_tb is None and error_detail is not None:
            exc_tb = error_detail.__traceback__
        
        file_name = exc_tb.tb_frame.f_code.co_filename if exc_tb else "Unknown File"
        line_number = exc_tb.tb_lineno if exc_tb else "Unknown Line"
        return f"{message} | Error: {error_detail} | File: {file_name} | Line: {line_number}"
    
    def __str__(self):
        return self.error_message
    