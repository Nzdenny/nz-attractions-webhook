# setup.py
import os

# 创建main.py
main_py = """import os
import json
from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/webhook/tally', methods=['POST'])
def tally_webhook():
    try:
        tally_data = request.json
        print(f"收到Tally数据: {tally_data}")
        return jsonify({"status": "success", "message": "数据接收成功"}), 200
    except Exception as e:
        print(f"处理Webhook时出错: {e}")
        return jsonify({"status": "error", "message": str(e)}), 500

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({"status": "healthy"}), 200

if __name__ == '__main__':
    print("启动NZ景点自动化服务器...")
    app.run(host='0.0.0.0', port=5000, debug=True)
"""

# 创建sequence_generator.py
sequence_generator_py = """import json
import os

class SequenceGenerator:
    def __init__(self, counter_file='counter.json'):
        self.counter_file = counter_file
        self._ensure_counter_file()
    
    def _ensure_counter_file(self):
        if not os.path.exists(self.counter_file):
            with open(self.counter_file, 'w') as f:
                json.dump({"counter": 1}, f)
    
    def get_next_id(self):
        with open(self.counter_file, 'r') as f:
            data = json.load(f)
        
        current = data["counter"]
        next_id = f"NZ-{current:04d}"
        
        data["counter"] = current + 1
        with open(self.counter_file, 'w') as f:
            json.dump(data, f)
        
        print(f"生成新ID: {next_id}")
        return next_id
"""

# 创建requirements.txt
requirements_txt = """flask==2.3.3
google-auth==2.22.0
google-api-python-client==2.95.0
notion-client==2.2.0
python-dotenv==1.0.0
gspread==5.11.0
"""

# 写入文件
with open('main.py', 'w', encoding='utf-8') as f:
    f.write(main_py)

with open('sequence_generator.py', 'w', encoding='utf-8') as f:
    f.write(sequence_generator_py)

with open('requirements.txt', 'w', encoding='utf-8') as f:
    f.write(requirements_txt)

print("文件创建完成！")