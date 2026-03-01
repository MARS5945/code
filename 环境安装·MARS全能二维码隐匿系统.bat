@echo off
title MARS QR System 环境安装程序
color 0a

echo =========================================
echo   正在初始化 MARS QR System 运行环境...
echo =========================================
echo.

echo [1/2] 正在升级 pip 到最新版本...
python -m pip install --upgrade pip

echo.
echo [2/2] 正在安装核心依赖库 (customtkinter, qrcode, Pillow)...
pip install customtkinter qrcode Pillow

echo.
echo =========================================
echo   环境安装完成！您可以直接运行程序了。
echo   也可以自己手动在CMD中运行：pip install customtkinter qrcode Pillow
echo =========================================
echo.
pause