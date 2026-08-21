@echo off
cd /d "d:\college find"
powershell -Command "
(Get-Content 'index.html' -Raw) -replace 'background: linear-gradient\(135deg, #e8f4f8 0%, #f0f8fb 100%\);', 'background: linear-gradient(135deg, rgba(232, 244, 248, 0.95) 0%, rgba(240, 248, 251, 0.95) 100%), url(''https://images.unsplash.com/photo-1523806377407-8bd3c3318a25?w=800&q=80'') center/cover no-repeat;' | Set-Content 'index.html'
Write-Host 'Background image added successfully!'
"
pause
