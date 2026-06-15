Kiro đã tích hợp sẵn AI-DLC vào Kiro, context được kiro lưu ở thư mục `.kiro`.
Để AI-DLC skill làm việc được với kiro, tạo syslink 2 thư mục specs, steering trong context vào .kiro là được.

### Linux / macOS

```bash
mkdir -p .kiro

rm -f .kiro/specs .kiro/steering
ln -s ../context/specs .kiro/specs
ln -s ../context/steering .kiro/steering
```

### Windows 

```powershell
New-Item -ItemType Directory -Force .kiro

Remove-Item .kiro\specs -Force -ErrorAction SilentlyContinue
Remove-Item .kiro\steering -Force -ErrorAction SilentlyContinue

New-Item -ItemType SymbolicLink -Path .kiro\specs -Target ..\context\specs
New-Item -ItemType SymbolicLink -Path .kiro\steering -Target ..\context\steering
```

```cmd
mkdir .kiro

mklink /D .kiro\specs ..\context\specs
mklink /D .kiro\steering ..\context\steering
```

*Trên Windows, tạo symlink có thể cần chạy terminal bằng Administrator*