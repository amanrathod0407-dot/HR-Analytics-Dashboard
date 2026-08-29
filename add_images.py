import os
from PIL import Image, ImageDraw

os.makedirs("images", exist_ok=True)

images_to_create = {
    "hr_dashboard_preview.png": ("Enterprise HR Analytics", "Executive Workforce Intelligence Dashboard"),
    "attrition_analysis.png": ("Attrition & Retention", "Predictive Risk & Department Breakdown"),
    "salary_trends.png": ("Salary & Compensation", "Compa-Ratio & Pay Distribution Trends")
}

for filename, (title, subtitle) in images_to_create.items():
    filepath = os.path.join("images", filename)
    img = Image.new('RGB', (1200, 630), color='#0f172a')
    d = ImageDraw.Draw(img)
    d.rectangle([40, 40, 1160, 590], outline='#38bdf8', width=3)
    d.text((80, 240), title, fill='#ffffff')
    d.text((80, 310), subtitle, fill='#38bdf8')
    img.save(filepath)
    print(f"✅ Created: {filepath}")

print("\n🚀 Sabhi images ban gayi hain!")