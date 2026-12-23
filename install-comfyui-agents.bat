@echo off
rem Install the ComfyUI prompter subagents from this repo into the global
rem OpenCode agents folder (~/.config/opencode/agents/comfyui/).
rem Re-run this after editing any agent file in .opencode\agents\comfyui\.
setlocal

set "SRC=%~dp0.opencode\agents\comfyui\"
set "DST=%USERPROFILE%\.config\opencode\agents\comfyui\"

if not exist "%SRC%prompter-image.md" (
    echo [ERROR] Agent sources not found at "%SRC%"
    echo Run this .bat from a checkout of comfyui-mcp-server.
    pause
    exit /b 1
)

if not exist "%DST%" mkdir "%DST%"

copy /Y "%SRC%*.md" "%DST%" >nul
if errorlevel 1 (
    echo [ERROR] Copy failed.
    pause
    exit /b 1
)

echo Installed to "%DST%":
for %%F in ("%DST%*.md") do echo   %%~nxF
echo.
echo These join the existing global "comfyui-prompter" (different IDs, no conflict).
echo Reload OpenCode config with /reload or start a new session to pick them up.
pause
