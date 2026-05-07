# 🏟️ AI Debate Arena

ระบบให้ AI 2 ตัว **คุย/ถกเถียงกัน** ภายใต้หัวข้อที่กำหนด
พร้อม log บทสนทนาทั้งหมดลงไฟล์ `.md` ที่อ่านง่าย

## ✨ Features

- 🤖 ให้ AI 2 Model สนทนากันอัตโนมัติ
- 📝 บันทึกบทสนทนาในรูปแบบ Markdown
- 🔍 Log prompt/response ที่ส่งหากัน
- 📊 สรุปบทสนทนาโดย AI
- ⚙️ ตั้งค่า persona, temperature, รอบได้

## 🚀 Quick Start

```bash
# 1. Clone & เข้าโปรเจค
cd ai-debate-arena

# 2. สร้าง virtual environment
python -m venv venv
source venv/bin/activate  # macOS/Linux
# venv\Scripts\activate   # Windows

# 3. ติดตั้ง dependencies
pip install -r requirements.txt

# 4. ตั้งค่า API keys
cp .env.example .env
# แก้ไข .env ใส่ API keys

# 5. รัน!
python main.py --topic "หมา vs แมว" --rounds 5
```

## 📁 Output ตัวอย่าง

ไฟล์จะถูกสร้างใน `outputs/` เช่น:
`outputs/debate_หมา_vs_แมว_20250101_143022.md`
