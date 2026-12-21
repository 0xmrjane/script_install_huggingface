# ติดตั้ง OpenThai OCR จาก Hugging Face บน Windows

ใช้ Python 3.12 แบบ 64 บิตและอินเทอร์เน็ตสำหรับติดตั้งครั้งแรก เปิด PowerShell ในโฟลเดอร์ repo แล้วรัน

```powershell
python install.py
```

สคริปต์สร้าง `ThaiScan\env` สำหรับแพ็กเกจ Python และดาวน์โหลด [OpenThai 2.2 OCR Markdown](https://huggingface.co/iapp/OpenThai2.2-OCR-Markdown-20261127/tree/015aebd216f6cf3c5afd74121e252ef12042569b) ลงใน `ThaiScan\model` จากนั้นตรวจ SHA-256 ของไฟล์น้ำหนัก ติดตั้งแพ็กเกจ OCR และ pypdfium2 ตรวจ dependency และลองโหลดโมเดลบน CPU แบบออฟไลน์

เมื่อสำเร็จจะแสดง `Offline CPU model loaded successfully.`

## เลือกตำแหน่งติดตั้งเอง

ใช้โฟลเดอร์ใหม่หรือโฟลเดอร์เฉพาะของ ThaiScan เพราะสคริปต์ติดตั้งจะปรับแพ็กเกจใน env และอาจอัปเดตไฟล์ใน model ใช้เฉพาะโฟลเดอร์ที่เชื่อถือได้ เนื่องจากสคริปต์ติดตั้งและเรียกโค้ดจากโมเดลด้วย `trust_remote_code=True`

```powershell
python install.py --target "E:\OCR\ThaiScan"
```

หากมี env และ model อยู่แล้ว ตรวจสอบได้โดยไม่ดาวน์โหลดหรือติดตั้งซ้ำ

```powershell
python install.py --target "E:\OCR\ThaiScan" --verify-only
```

การตรวจนี้ทดสอบการโหลดโมเดล ยังไม่ได้อ่านเอกสารจริง ตัวติดตั้งไม่รวมหน้าจอ ThaiScan หรือการนำข้อมูลเข้า Express
