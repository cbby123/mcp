@echo off
start python bridge_service.py
timeout /t 2 /nobreak
start index.html
echo 服务已启动，前端已打开
pause