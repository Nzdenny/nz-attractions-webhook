# google_sheets_manager.py
import gspread
from google.oauth2.service_account import Credentials
import os

class GoogleSheetsManager:
    def __init__(self):
        self.setup_client()
    
    def setup_client(self):
        try:
            # 设置Google Sheets API认证
            scope = ['https://spreadsheets.google.com/feeds',
                    'https://www.googleapis.com/auth/drive']
            
            # 检查凭据文件
            if not os.path.exists('credentials.json'):
                print("警告: 未找到credentials.json文件，Google Sheets功能将不可用")
                self.client = None
                return
                
            creds = Credentials.from_service_account_file(
                'credentials.json', scopes=scope)
            self.client = gspread.authorize(creds)
            
            # 打开表格
            self.sheet = self.client.open("NZ景点").sheet1
            print("Google Sheets连接成功")
            
        except Exception as e:
            print(f"Google Sheets连接失败: {e}")
            self.client = None
    
    def add_attraction(self, data):
        if self.client is None:
            print("Google Sheets未连接，跳过数据写入")
            return
            
        try:
            # 添加新行到Google Sheets
            row = [
                data['id'],
                data['chinese_name'],
                data['english_name'],
                data['region'],
                data['attraction_type']
            ]
            self.sheet.append_row(row)
            print(f"成功写入Google Sheets: {data['id']}")
        except Exception as e:
            print(f"写入Google Sheets失败: {e}")