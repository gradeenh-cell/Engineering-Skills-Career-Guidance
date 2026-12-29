[Setup]
AppName=Engineering Skills & Career Guidance
AppVersion=1.0
AppPublisher=BTEC Engineering Guidance
DefaultDirName={autopf}\EngineeringSkillsCareerGuidance
DefaultGroupName=Engineering Skills & Career Guidance
OutputDir=installer_output
OutputBaseFilename=Engineering_Skills_Setup
Compression=lzma2
SolidCompression=yes
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
SetupIconFile=app_icon.ico
UninstallDisplayIcon={app}\desktop_app.exe
DisableProgramGroupPage=yes

[Files]
Source: "dist\desktop_app\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{autoprograms}\Engineering Skills & Career Guidance"; Filename: "{app}\desktop_app.exe"; IconFilename: "{app}\desktop_app.exe"
Name: "{autodesktop}\Engineering Skills & Career Guidance"; Filename: "{app}\desktop_app.exe"; IconFilename: "{app}\desktop_app.exe"; Tasks: desktopicon

[Tasks]
Name: "desktopicon"; Description: "Create a &desktop shortcut"; GroupDescription: "Additional icons:"; Flags: unchecked

[Run]
Filename: "{app}\desktop_app.exe"; Description: "Launch Engineering Skills & Career Guidance"; Flags: nowait postinstall skipifsilent