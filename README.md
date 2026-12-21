# ติดตั้ง OpenThai OCR จาก Hugging Face บน Windows

ใช้ Python 3.12 แบบ 64 บิตและอินเทอร์เน็ตสำหรับการติดตั้งครั้งแรก เปิด PowerShell ในโฟลเดอร์ที่มี `install.py` แล้วเปลี่ยนเฉพาะพาธหลัง `--target` เป็นตำแหน่งที่ต้องการ

```powershell
python install.py --target "D:\Models\OCR"
```

สคริปต์จะสร้างสองโฟลเดอร์ในตำแหน่งที่เลือก

- `env\` เก็บ Python และแพ็กเกจสำหรับ OCR และ PDF
- `model\` เก็บไฟล์ [OpenThai 2.2 OCR Markdown](https://huggingface.co/iapp/OpenThai2.2-OCR-Markdown-20261127/tree/015aebd216f6cf3c5afd74121e252ef12042569b)

หากรัน `python install.py` โดยไม่ระบุพาธ สคริปต์จะใช้โฟลเดอร์ `runtime` ข้างไฟล์ `install.py`

เลือกโฟลเดอร์ใหม่หรือโฟลเดอร์ที่ไว้ใจได้และแยกไว้สำหรับการติดตั้งนี้ สคริปต์อาจปรับแพ็กเกจใน `env` และไฟล์ใน `model` โดยเรียกใช้โค้ดจากโมเดลผ่าน `trust_remote_code=True`

## ตรวจสอบการติดตั้ง

สคริปต์ตรวจ SHA-256 ของไฟล์น้ำหนัก ตรวจ dependency และลองโหลดโมเดลบน CPU แบบออฟไลน์ เมื่อสำเร็จจะแสดง `Offline CPU model loaded successfully.`

หากต้องการตรวจซ้ำโดยไม่ดาวน์โหลดหรือติดตั้งแพ็กเกจ ให้ใช้พาธเดิมพร้อม `--verify-only`

```powershell
python install.py --target "D:\Models\OCR" --verify-only
```

หากใช้ตำแหน่งเริ่มต้น ให้รัน `python install.py --verify-only` การตรวจนี้ครอบคลุมการโหลดโมเดล ยังไม่ได้ทดสอบอ่านเอกสาร
