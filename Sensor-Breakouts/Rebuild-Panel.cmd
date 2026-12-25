@echo off
setlocal
cd /d "%~dp0"
set "K=%ProgramFiles%\KiCad\10.0\bin"
set "P=Fabrication\Sensor-Panel"
"%K%\kicad-cli.exe" pcb drc --refill-zones --schematic-parity --exit-code-violations -o "%TEMP%\Sensor-source-drc.rpt" Sensor-Breakouts.kicad_pcb || goto fail
"%K%\python.exe" build_panel.py || goto fail
"%K%\kicad-cli.exe" pcb drc --refill-zones --save-board --exit-code-violations -o "%TEMP%\Sensor-panel-drc.rpt" "%P%.kicad_pcb" || goto fail
"%K%\kicad-cli.exe" pcb export pdf -l Edge.Cuts --common-layers User.1 --black-and-white -o "%P%.pdf" "%P%.kicad_pcb" || goto fail
"%K%\kicad-cli.exe" pcb export gerbers -l Edge.Cuts --common-layers User.1 -o "Fabrication/" "%P%.kicad_pcb" || goto fail
"%K%\kicad-cli.exe" pcb render --side top --width 1800 --height 1800 -o "%P%.png" "%P%.kicad_pcb" || goto fail
echo Panel updated.
exit /b 0
:fail
echo Rebuild failed. Check the reports in %TEMP% before using the panel.
if "%1"=="" pause
exit /b 1

