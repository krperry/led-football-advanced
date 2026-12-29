; Inno Setup script. Run build.ps1, which compiles the game first.
#ifndef AppVersion
  #define AppVersion "1.0.0"
#endif

[Setup]
AppId={{70F6CD8E-27CA-5FFD-8413-07DDC4B37EB5}
AppName=LED Football Advanced
AppVersion={#AppVersion}
AppVerName=LED Football Advanced {#AppVersion}
DefaultDirName={autopf}\LED Football Advanced
DefaultGroupName=LED Football Advanced
DisableProgramGroupPage=yes
; Installs for the current user, so no administrator password is needed.
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0
OutputDir=dist
OutputBaseFilename=LEDFootballAdvancedSetup-{#AppVersion}
UninstallDisplayIcon={app}\LEDFootballAdvanced.exe
SetupIconFile=assets\icon.ico
Compression=lzma2
SolidCompression=yes
WizardStyle=modern

[Tasks]
Name: "desktopicon"; Description: "Put a shortcut on the &desktop"

[InstallDelete]
; Clear the old version's libraries when upgrading.
Type: filesandordirs; Name: "{app}\_internal"

[Files]
Source: "dist\LEDFootballAdvanced\*"; DestDir: "{app}"; Flags: recursesubdirs ignoreversion

[Icons]
Name: "{autoprograms}\LED Football Advanced"; Filename: "{app}\LEDFootballAdvanced.exe"
Name: "{autodesktop}\LED Football Advanced"; Filename: "{app}\LEDFootballAdvanced.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\LEDFootballAdvanced.exe"; Description: "&Play LED Football Advanced now"; Flags: nowait postinstall skipifsilent
