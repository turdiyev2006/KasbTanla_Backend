from io import BytesIO
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.units import cm

def build_result_pdf(result, recommendations):
    buf = BytesIO()
    c = canvas.Canvas(buf, pagesize=A4)
    w, h = A4
    y = h - 2*cm

    def line(text, size=12, dy=16):
        nonlocal y
        c.setFont("Helvetica", size)
        c.drawString(2*cm, y, text)
        y -= dy

    line("KasbTanla — Test hisobot", 16, 22)
    u = result.user
    line(f"Foydalanuvchi: {u.username}")
    line(f"Sana: {result.created_at.strftime('%Y-%m-%d %H:%M')}")

    line("Ballar:", 14, 20)
    for k, v in result.scores.items():
        line(f"  - {k}: {v}")

    line(f"Jami: {result.total}", 14, 20)
    line("Tavsiya etilgan kasblar:", 14, 20)
    for r in recommendations[:5]:
        line(f"  - {r['career']['name']}  (o'xshashlik: {int(r['similarity']*100)}%)")

    c.showPage()
    c.save()
    buf.seek(0)
    return buf.getvalue()
