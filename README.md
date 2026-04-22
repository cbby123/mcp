# MCP 天气查询服务
基于 Model Context Protocol 实现的天气查询工具，包含服务端、API桥接和前端页面。

## 功能
- MCP 天气查询工具
- FastAPI 桥接服务
- 现代化前端界面

## 安装依赖
```bash
pip install -r requirements.txt
启动方式
启动桥接服务：
bash

运行
python bridge_service.py
双击打开 index.html 即可使用。
项目结构
mcp_server.py：MCP 服务端（天气工具）
bridge_service.py：FastAPI 桥接服务
index.html：前端天气查询页面
requirements.txt：项目依赖