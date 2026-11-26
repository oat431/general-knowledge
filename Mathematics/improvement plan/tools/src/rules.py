"""Content acceptance rules per note: (label, regex, minimum matches). Case-insensitive, multiline.

Rules check that named topics are present, not that they are correct: accuracy is the auditor's G8 spot-read.
"""
TYPES = r'^###\s*Type\s+\d'

RULES = {
    # ---------------- MATH-WP01: lower-secondary algebra (new)
    '21_Exponents_and_Scientific_Notation': [
        ('exponent laws (เลขยกกำลัง)', r'เลขยกกำลัง|exponent', 6),
        ('zero and negative exponents', r'a\^\{?0\}?|a\^\{-|\^\{-\s*n\}|เลขชี้กำลังเป็นศูนย์|เลขชี้กำลังเป็นจำนวนเต็มลบ|negative exponent|zero exponent', 3),
        ('scientific notation (สัญกรณ์วิทยาศาสตร์)', r'สัญกรณ์วิทยาศาสตร์|scientific notation', 3),
        ('worked problem types', TYPES, 3),
    ],
    '22_Polynomials_and_Factoring': [
        ('monomials (เอกนาม)', r'เอกนาม|monomial', 3),
        ('polynomials (พหุนาม)', r'พหุนาม|polynomial', 6),
        ('factoring (การแยกตัวประกอบ)', r'แยกตัวประกอบ|factori[sz]', 6),
        ('perfect squares and difference of squares', r'กำลังสองสมบูรณ์|perfect square|ผลต่างของกำลังสอง|difference of (two )?squares', 3),
        ('degree above two (sum/difference of cubes)', r'ผลบวกของกำลังสาม|ผลต่างของกำลังสาม|sum of (two )?cubes|difference of (two )?cubes', 2),
        ('worked problem types', TYPES, 3),
    ],
    '23_Quadratic_Equations_and_Functions': [
        ('quadratic equations (สมการกำลังสองตัวแปรเดียว)', r'สมการกำลังสอง|quadratic equation', 4),
        ('quadratic formula', r'\\frac\{-b|quadratic formula|สูตรกำลังสอง', 1),
        ('quadratic functions (ฟังก์ชันกำลังสอง)', r'ฟังก์ชันกำลังสอง|quadratic function', 3),
        ('parabola and vertex', r'พาราโบลา|parabola|จุดยอด|vertex', 4),
        ('worked problem types', TYPES, 3),
    ],
    '24_Systems_of_Linear_Equations': [
        ('systems of two-variable linear equations', r'ระบบสมการเชิงเส้นสองตัวแปร|system of (two )?linear equations|ระบบสมการ', 4),
        ('substitution method', r'การแทนค่า|substitution', 2),
        ('elimination method', r'การกำจัดตัวแปร|elimination', 2),
        ('graphical solution', r'กราฟ|graph', 3),
        ('worked problem types', TYPES, 3),
    ],
    # ---------------- MATH-WP02: lower-secondary geometry (new)
    '26_Geometric_Constructions': [
        ('compass (วงเวียน)', r'วงเวียน|compass', 4),
        ('straightedge (สันตรง)', r'สันตรง|straightedge', 3),
        ('dynamic geometry software', r'GeoGebra|Sketchpad|เรขาคณิตพลวัต|dynamic geometry', 2),
        ('bisectors (แบ่งครึ่ง)', r'แบ่งครึ่ง|bisect', 3),
        ('perpendiculars (ตั้งฉาก)', r'ตั้งฉาก|perpendicular', 3),
        ('construction steps as a mermaid flowchart', r'```mermaid', 1),
    ],
    '27_Geometric_Transformations': [
        ('translation (การเลื่อนขนาน)', r'เลื่อนขนาน|translation', 3),
        ('reflection (การสะท้อน)', r'สะท้อน|reflection', 3),
        ('rotation (การหมุน)', r'การหมุน|rotation', 3),
        ('coordinate rules', r'\(x,\s*y\)|พิกัด|coordinate', 3),
        ('worked problem types', TYPES, 3),
    ],
    '28_Similarity_and_Trigonometric_Ratios': [
        ('similar triangles (รูปสามเหลี่ยมที่คล้ายกัน)', r'คล้าย|similar', 5),
        ('sine', r'\\sin|ไซน์', 3),
        ('cosine', r'\\cos|โคไซน์', 3),
        ('tangent', r'\\tan|แทนเจนต์', 3),
        ('special angles 30, 45, 60', r'30\^\\circ|45\^\\circ|60\^\\circ|30°|45°|60°', 3),
        ('angles of elevation and depression', r'มุมเงย|มุมก้ม|angle of elevation|angle of depression', 2),
        ('worked problem types', TYPES, 3),
    ],
    '29_Circle_Theorems': [
        ('chords (คอร์ด)', r'คอร์ด|chord', 3),
        ('tangents (เส้นสัมผัส)', r'เส้นสัมผัส|tangent', 3),
        ('inscribed angles (มุมในส่วนโค้งของวงกลม)', r'มุมในส่วนโค้ง|inscribed angle', 2),
        ('central angles (มุมที่จุดศูนย์กลาง)', r'มุมที่จุดศูนย์กลาง|central angle', 2),
        ('theorems stated', r'ทฤษฎีบท|theorem', 5),
        ('worked problem types', TYPES, 3),
    ],
    # ---------------- MATH-WP03: money math (new)
    '25_Time_and_Money': [
        ('baht and satang (บาท, สตางค์)', r'บาท', 4),
        ('satang', r'สตางค์', 2),
        ('coins and banknotes (เหรียญ, ธนบัตร)', r'เหรียญ|ธนบัตร|coin|banknote', 2),
        ('telling time (การบอกเวลา, นาฬิกา)', r'นาฬิกา|การบอกเวลา|clock', 3),
        ('duration (ระยะเวลา)', r'ระยะเวลา|duration|elapsed', 2),
        ('calendar (ปฏิทิน)', r'ปฏิทิน|calendar', 1),
        ('worked problem types', TYPES, 3),
    ],
    '24_Interest_and_Time_Value_of_Money': [
        ('simple interest (ดอกเบี้ยคงต้น)', r'ดอกเบี้ยคงต้น|simple interest', 2),
        ('compound interest (ดอกเบี้ยทบต้น)', r'ดอกเบี้ยทบต้น|compound interest', 3),
        ('present value (มูลค่าปัจจุบัน)', r'มูลค่าปัจจุบัน|present value', 3),
        ('future value (มูลค่าอนาคต)', r'มูลค่าอนาคต|future value', 3),
        ('annuity and instalments (ค่างวด)', r'ค่างวด|annuity|installment|instalment', 3),
        ('worked problem types', TYPES, 4),
    ],
    # ---------------- thin-topic patches in realignment WPs
    '11_Basic_Algebra': [
        ('linear inequalities in one variable (ม.3)', r'อสมการเชิงเส้น|linear inequalit', 4),
    ],
    '12_Geometry_Shapes': [
        ('cross-sections (หน้าตัด)', r'หน้าตัด|cross[- ]section', 2),
        ('front, side and top views', r'ด้านหน้า|ด้านข้าง|ด้านบน|front view|side view|top view', 3),
    ],
    '18_Statistics_Data_Handling': [
        ('dot plots (แผนภาพจุด)', r'แผนภาพจุด|dot plot', 2),
        ('stem-and-leaf plots (แผนภาพต้น-ใบ)', r'ต้น\s*-\s*ใบ|stem[- ]and[- ]leaf', 2),
        ('box plots (แผนภาพกล่อง)', r'แผนภาพกล่อง|box plot', 2),
        ('histograms (ฮิสโทแกรม)', r'ฮิสโทแกรม|histogram', 2),
    ],
    '19_Probability': [
        ('random experiments (การทดลองสุ่ม)', r'การทดลองสุ่ม|random experiment', 2),
    ],
    '17_Sets': [
        ('states the official ม.4 placement', r'ม\.4', 1),
    ],
    # ---------------- MATH-WP07: Advance content patches
    '06_Exponential_and_Logarithmic_Functions': [
        ('radicals (กรณฑ์)', r'กรณฑ์|radical', 2),
        ('rational exponents', r'\^\{\\frac|\\sqrt\[n\]|rational exponent|เลขชี้กำลังเป็นจำนวนตรรกยะ', 2),
    ],
    '09_Trigonometric_Equations': [
        ('law of sines (กฎของไซน์)', r'กฎของไซน์|law of sines', 2),
        ('law of cosines (กฎของโคไซน์)', r'กฎของโคไซน์|law of cosines', 2),
    ],
    '05_Functions': [
        ('step functions (ฟังก์ชันขั้นบันได)', r'ขั้นบันได|step function', 2),
    ],
}
