# notion_manager.py
from notion_client import Client
import os

class NotionManager:
    def __init__(self):
        self.setup_client()
    
    def setup_client(self):
        try:
            # 从环境变量获取Notion令牌
            notion_token = os.getenv('NOTION_TOKEN')
            if not notion_token:
                print("警告: 未设置NOTION_TOKEN环境变量，Notion功能将不可用")
                self.client = None
                return
                
            self.client = Client(auth=notion_token)
            print("Notion连接成功")
            
        except Exception as e:
            print(f"Notion连接失败: {e}")
            self.client = None
    
    def add_attraction(self, data):
        if self.client is None:
            print("Notion未连接，跳过数据同步")
            return
            
        try:
            # 这里需要您提供Notion数据库ID
            database_id = os.getenv('NOTION_DATABASE_ID')
            if not database_id:
                print("警告: 未设置NOTION_DATABASE_ID环境变量")
                return
                
            # 创建新页面
            new_page = {
                "景点ID": {"title": [{"text": {"content": data['id']}}]},
                "景点中文名": {"rich_text": [{"text": {"content": data['chinese_name']}}]},
                "景点英文名": {"rich_text": [{"text": {"content": data['english_name']}}]},
                "所属群岛": {"select": {"name": data['region']}},
                "景点类型标签": {"rich_text": [{"text": {"content": data['attraction_type']}}]}
            }
            
            self.client.pages.create(
                parent={"database_id": database_id},
                properties=new_page
            )
            print(f"成功同步到Notion: {data['id']}")
            
        except Exception as e:
            print(f"同步到Notion失败: {e}")