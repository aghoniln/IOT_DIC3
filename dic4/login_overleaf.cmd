@echo off
chcp 65001 >nul
echo ==========================================================
echo   DIC4 Overleaf MCP Browser Login
echo   A Chrome window will open to https://www.overleaf.com
echo   Please log in to your Overleaf account; this window will
echo   automatically detect login and save your session!
echo ==========================================================
"%USERPROFILE%\tools\node\overleaf-mcp.cmd" login
pause
