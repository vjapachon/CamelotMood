@echo off
rem Modifie l URL de ton Navidrome puis double-clique ce fichier
set NAVIDROME=http://192.168.1.10:4533
start http://localhost:8080
python serve.py %NAVIDROME%
pause
