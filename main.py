from flask import Flask, render_template
import cv2
from skimage.metrics import structural_similarity as ssim

app = Flask(__name__)

@app.route("/")
def index():
    # تحميل الصور
    img1 = cv2.imread("assets/images/original.png")
    img2 = cv2.imread("assets/images/original.png")

    # التحقق من الصور
    if img1 is None or img2 is None:
        return "Error: Could not load one or both images."

    # إعادة تحجيم الصورة الثانية لتطابق الأولى
    img2 = cv2.resize(img2, (img1.shape[1], img1.shape[0]))

    # تحويل الرمادي
    gray1 = cv2.cvtColor(img1, cv2.COLOR_BGR2GRAY)
    gray2 = cv2.cvtColor(img2, cv2.COLOR_BGR2GRAY)

    # حساب التشابه
    score, _ = ssim(gray1, gray2, full=True)
    similarity = round(score * 100, 2)

    # تحديد النص المناسب
    if similarity > 90:
        result_text = "Almost identical images"
        css_class = "similar"
    elif similarity > 60:
        result_text = "There is moderate similarity"
        css_class = "moderate"
    else:
        result_text = "The images are different"
        css_class = "different"

    # إرسال النتائج إلى HTML
    return render_template(
        "report.html",
        similarity=similarity,
        result_text=result_text,
        css_class=css_class
    )

if __name__ == "__main__":
    app.run(debug=True)