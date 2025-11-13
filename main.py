import os
import json
from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

@app.route('/webhook/tally', methods=['POST'])
def tally_webhook():
    try:
        tally_data = request.json
        print("收到Tally数据:", tally_data)
        
        # 这里可以添加处理Tally数据的逻辑
        # 例如生成序号、保存到数据库等
        
        return jsonify({"status": "success", "message": "数据接收成功"}), 200
    except Exception as e:
        print("处理Webhook时出错:", e)
        return jsonify({"status": "error", "message": str(e)}), 500

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({"status": "healthy"}), 200

if __name__ == '__main__':
    print("启动NZ景点自动化服务器...")
    print("请按照以下步骤设置公网访问:")
    print("1. 保持此服务器运行")
    print("2. 打开一个新的CMD窗口")
    print("3. 运行命令: ssh -o StrictHostKeyChecking=no -R 80:localhost:5000 nokey@localhost.run")
    print("4. 复制输出的公网URL")
    app.run(host='0.0.0.0', port=5000, debug=True)