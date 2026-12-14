import os, zipfile

root = r"C:\Users\Administrator\Doubao\chats\2026-12-14\new-chat"
src = os.path.join(root, "apk-project")
out = os.path.join(root, "李庭空调记账_APK工程.zip")

if os.path.exists(out):
    os.remove(out)

count = 0
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    for base, dirs, files in os.walk(src):
        for f in files:
            full = os.path.join(base, f)
            rel = os.path.relpath(full, src)
            z.write(full, os.path.join("apk-project", rel).replace("\\", "/"))
            count += 1

print("files:", count)
print("zip:", out, os.path.getsize(out), "bytes")
with zipfile.ZipFile(out) as z:
    for n in z.namelist():
        print(" ", n)
