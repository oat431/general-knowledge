"""Mathematics improvement plan: single source of truth for home notes, work packages and audit marks.

Every core indicator (ตัวชี้วัด, 157) and every additional outcome (ผลการเรียนรู้เพิ่มเติม, 32)
has exactly ONE home note. Every note belongs to exactly ONE work package.
Codes: core "ค1.1 ป.4/7-12"; additional "<strand> <grade> G<table>/<n>" with strand short names below.
"""

F = 'Mathematics/Fundamental/'
A = 'Mathematics/Advance/'

# strand short names used in additional-outcome codes
STRAND = {'จำนวนและพีชคณิต': 'พีชคณิต', 'การวัดและเรขาคณิต': 'เรขาคณิต',
          'สถิติและความน่าจะเป็น': 'สถิติ', 'แคลคูลัส': 'แคลคูลัส'}

# new notes: basename -> folder
NEW = {
    '21_Exponents_and_Scientific_Notation': F,
    '22_Polynomials_and_Factoring': F,
    '23_Quadratic_Equations_and_Functions': F,
    '24_Systems_of_Linear_Equations': F,
    '25_Time_and_Money': F,
    '26_Geometric_Constructions': F,
    '27_Geometric_Transformations': F,
    '28_Similarity_and_Trigonometric_Ratios': F,
    '29_Circle_Theorems': F,
    '24_Interest_and_Time_Value_of_Money': A,
}

# (standard, grade, first, last, home note)
HOME = [
    # ---- ค1.1 numbers and operations
    ('ค1.1', 'ป.1', 1, 3, '01_Numbers_and_Numeration'), ('ค1.1', 'ป.1', 4, 5, '02_Arithmetic_Operations'),
    ('ค1.1', 'ป.2', 1, 3, '01_Numbers_and_Numeration'), ('ค1.1', 'ป.2', 4, 8, '02_Arithmetic_Operations'),
    ('ค1.1', 'ป.3', 1, 2, '01_Numbers_and_Numeration'), ('ค1.1', 'ป.3', 3, 4, '05_Fractions'),
    ('ค1.1', 'ป.3', 5, 9, '02_Arithmetic_Operations'), ('ค1.1', 'ป.3', 10, 11, '05_Fractions'),
    ('ค1.1', 'ป.4', 1, 2, '01_Numbers_and_Numeration'), ('ค1.1', 'ป.4', 3, 4, '05_Fractions'),
    ('ค1.1', 'ป.4', 5, 6, '06_Decimals'), ('ค1.1', 'ป.4', 7, 12, '02_Arithmetic_Operations'),
    ('ค1.1', 'ป.4', 13, 14, '05_Fractions'), ('ค1.1', 'ป.4', 15, 16, '06_Decimals'),
    ('ค1.1', 'ป.5', 1, 1, '06_Decimals'), ('ค1.1', 'ป.5', 2, 2, '09_Ratios_and_Proportions'),
    ('ค1.1', 'ป.5', 3, 5, '05_Fractions'), ('ค1.1', 'ป.5', 6, 8, '06_Decimals'),
    ('ค1.1', 'ป.5', 9, 9, '08_Percentages'),
    ('ค1.1', 'ป.6', 1, 1, '05_Fractions'), ('ค1.1', 'ป.6', 2, 3, '09_Ratios_and_Proportions'),
    ('ค1.1', 'ป.6', 4, 6, '03_Factors_Multiples_and_Number_Theory'), ('ค1.1', 'ป.6', 7, 8, '05_Fractions'),
    ('ค1.1', 'ป.6', 9, 10, '06_Decimals'), ('ค1.1', 'ป.6', 11, 11, '09_Ratios_and_Proportions'),
    ('ค1.1', 'ป.6', 12, 12, '08_Percentages'),
    ('ค1.1', 'ม.1', 1, 1, '07_Rational_Numbers'), ('ค1.1', 'ม.1', 2, 2, '21_Exponents_and_Scientific_Notation'),
    ('ค1.1', 'ม.1', 3, 3, '09_Ratios_and_Proportions'),
    ('ค1.1', 'ม.2', 1, 1, '21_Exponents_and_Scientific_Notation'), ('ค1.1', 'ม.2', 2, 2, '07_Rational_Numbers'),
    ('ค1.1', 'ม.4', 1, 1, '01_Sets_and_Logic'),
    ('ค1.1', 'ม.5', 1, 1, '06_Exponential_and_Logarithmic_Functions'),
    # ---- ค1.2 patterns, functions, sequences
    ('ค1.2', 'ป.1', 1, 1, '10_Patterns_and_Algebraic_Thinking'), ('ค1.2', 'ป.3', 1, 1, '10_Patterns_and_Algebraic_Thinking'),
    ('ค1.2', 'ป.6', 1, 1, '10_Patterns_and_Algebraic_Thinking'),
    ('ค1.2', 'ม.2', 1, 2, '22_Polynomials_and_Factoring'), ('ค1.2', 'ม.3', 1, 1, '22_Polynomials_and_Factoring'),
    ('ค1.2', 'ม.3', 2, 2, '23_Quadratic_Equations_and_Functions'),
    ('ค1.2', 'ม.5', 1, 1, '05_Functions'), ('ค1.2', 'ม.5', 2, 2, '08_Sequences_and_Series'),
    # ---- ค1.3 expressions, equations, inequalities
    ('ค1.3', 'ม.1', 1, 1, '11_Basic_Algebra'), ('ค1.3', 'ม.1', 2, 3, '16_Coordinate_Plane'),
    ('ค1.3', 'ม.3', 1, 1, '11_Basic_Algebra'), ('ค1.3', 'ม.3', 2, 2, '23_Quadratic_Equations_and_Functions'),
    ('ค1.3', 'ม.3', 3, 3, '24_Systems_of_Linear_Equations'),
    ('ค1.3', 'ม.5', 1, 1, '24_Interest_and_Time_Value_of_Money'),
    # ---- ค2.1 measurement
    ('ค2.1', 'ป.1', 1, 2, '13_Measurement'),
    ('ค2.1', 'ป.2', 1, 1, '25_Time_and_Money'), ('ค2.1', 'ป.2', 2, 6, '13_Measurement'),
    ('ค2.1', 'ป.3', 1, 2, '25_Time_and_Money'), ('ค2.1', 'ป.3', 3, 13, '13_Measurement'),
    ('ค2.1', 'ป.4', 1, 1, '25_Time_and_Money'), ('ค2.1', 'ป.4', 2, 2, '12_Geometry_Shapes'),
    ('ค2.1', 'ป.4', 3, 3, '14_Area_and_Perimeter'),
    ('ค2.1', 'ป.5', 1, 2, '13_Measurement'), ('ค2.1', 'ป.5', 3, 3, '15_Volume_and_Surface_Area'),
    ('ค2.1', 'ป.5', 4, 4, '14_Area_and_Perimeter'),
    ('ค2.1', 'ป.6', 1, 1, '15_Volume_and_Surface_Area'), ('ค2.1', 'ป.6', 2, 3, '14_Area_and_Perimeter'),
    ('ค2.1', 'ม.2', 1, 2, '15_Volume_and_Surface_Area'), ('ค2.1', 'ม.3', 1, 2, '15_Volume_and_Surface_Area'),
    # ---- ค2.2 geometry
    ('ค2.2', 'ป.1', 1, 1, '12_Geometry_Shapes'), ('ค2.2', 'ป.2', 1, 1, '12_Geometry_Shapes'),
    ('ค2.2', 'ป.3', 1, 1, '12_Geometry_Shapes'), ('ค2.2', 'ป.4', 1, 2, '12_Geometry_Shapes'),
    ('ค2.2', 'ป.5', 1, 4, '12_Geometry_Shapes'), ('ค2.2', 'ป.6', 1, 4, '12_Geometry_Shapes'),
    ('ค2.2', 'ม.1', 1, 1, '26_Geometric_Constructions'), ('ค2.2', 'ม.1', 2, 2, '12_Geometry_Shapes'),
    ('ค2.2', 'ม.2', 1, 1, '26_Geometric_Constructions'), ('ค2.2', 'ม.2', 2, 2, '12_Geometry_Shapes'),
    ('ค2.2', 'ม.2', 3, 3, '27_Geometric_Transformations'), ('ค2.2', 'ม.2', 4, 5, '12_Geometry_Shapes'),
    ('ค2.2', 'ม.3', 1, 2, '28_Similarity_and_Trigonometric_Ratios'), ('ค2.2', 'ม.3', 3, 3, '29_Circle_Theorems'),
    # ---- ค3.1 statistics
    ('ค3.1', 'ป.1', 1, 1, '18_Statistics_Data_Handling'), ('ค3.1', 'ป.2', 1, 1, '18_Statistics_Data_Handling'),
    ('ค3.1', 'ป.3', 1, 2, '18_Statistics_Data_Handling'), ('ค3.1', 'ป.4', 1, 1, '18_Statistics_Data_Handling'),
    ('ค3.1', 'ป.5', 1, 2, '18_Statistics_Data_Handling'), ('ค3.1', 'ป.6', 1, 1, '18_Statistics_Data_Handling'),
    ('ค3.1', 'ม.1', 1, 1, '18_Statistics_Data_Handling'), ('ค3.1', 'ม.2', 1, 1, '18_Statistics_Data_Handling'),
    ('ค3.1', 'ม.3', 1, 1, '18_Statistics_Data_Handling'), ('ค3.1', 'ม.6', 1, 1, '19_Statistics'),
    # ---- ค3.2 counting and probability
    ('ค3.2', 'ม.3', 1, 1, '19_Probability'), ('ค3.2', 'ม.4', 1, 2, '17_Probability'),
]

# additional outcomes: (code prefix "<strand> <grade> G<n>", first, last, home)
OUT_HOME = [
    ('พีชคณิต ม.4 G1', 1, 2, '01_Sets_and_Logic'), ('พีชคณิต ม.4 G1', 3, 3, '02_Real_Numbers_and_Inequalities'),
    ('พีชคณิต ม.5 G1', 1, 2, '10_Complex_Numbers'),
    ('พีชคณิต ม.4 G2', 1, 2, '05_Functions'), ('พีชคณิต ม.4 G2', 3, 3, '06_Exponential_and_Logarithmic_Functions'),
    ('พีชคณิต ม.5 G2', 1, 1, '07_Trigonometric_Functions'),
    ('พีชคณิต ม.6 G2', 1, 4, '08_Sequences_and_Series'),
    ('พีชคณิต ม.4 G3', 1, 1, '03_Algebraic_Expressions'), ('พีชคณิต ม.4 G3', 2, 3, '02_Real_Numbers_and_Inequalities'),
    ('พีชคณิต ม.4 G3', 4, 4, '06_Exponential_and_Logarithmic_Functions'),
    ('พีชคณิต ม.5 G3', 1, 2, '09_Trigonometric_Equations'), ('พีชคณิต ม.5 G3', 3, 5, '11_Matrices_and_Determinants'),
    ('พีชคณิต ม.5 G3', 6, 6, '10_Complex_Numbers'),
    ('เรขาคณิต ม.4 G1', 1, 1, '12_Analytic_Geometry'), ('เรขาคณิต ม.5 G1', 1, 2, '13_Vectors'),
    ('สถิติ ม.5 G1', 1, 2, '17_Probability'), ('สถิติ ม.6 G1', 1, 1, '18_Probability_Distributions'),
    ('แคลคูลัส ม.6 G1', 1, 1, '14_Limits_and_Continuity'), ('แคลคูลัส ม.6 G1', 2, 2, '15_Differentiation'),
    ('แคลคูลัส ม.6 G1', 3, 3, '16_Integration'),
]

# Advance notes with no official outcome (kept as enrichment)
ENRICHMENT = {
    '04_Systems_of_Equations': 'Systems of linear equations are core ม.3 (ค1.3 ม.3/3, home: 24_Systems_of_Linear_Equations); matrix methods are ม.5 (home: 11_Matrices_and_Determinants). Keep as a bridge and extension note.',
    '20_Discrete_Mathematics': 'Not in the 2560 additional outcomes; counting principles live in 17_Probability.',
    '21_Mathematical_Reasoning': 'Proof and reasoning extend the logic outcome homed in 01_Sets_and_Logic.',
    '22_Linear_Programming': 'Linear programming was dropped from the 2560 curriculum.',
    '23_Differential_Equations': 'University-level extension of 15 and 16.',
}
# Fundamental notes with no home indicator (support / enrichment)
SUPPORT = {
    '04_Integers': 'Integers are part of ค1.1 ม.1/1 (homed in 07_Rational_Numbers): this note teaches the integer half of that indicator.',
    '17_Sets': 'Sets are officially introduced at ม.4 (ค1.1 ม.4/1, home: 01_Sets_and_Logic): this note is an early-start enrichment note.',
    '20_Mathematical_Processes': 'Mathematical skills and processes (ทักษะและกระบวนการทางคณิตศาสตร์) run through every standard; no indicator is homed here.',
}

COURSE = {'ม.4': 'ค301', 'ม.5': 'ค302', 'ม.6': 'ค303'}  # vault's own year labels for the Sci-Math track

# work packages: (id, title, findings, priority, depends, notes, slug)
WP = [
    ('MATH-WP01', 'Lower-secondary algebra: four new notes', 'F1, F8', 'P1', '',
     ['21_Exponents_and_Scientific_Notation', '22_Polynomials_and_Factoring', '23_Quadratic_Equations_and_Functions',
      '24_Systems_of_Linear_Equations'], 'Lower_Secondary_Algebra'),
    ('MATH-WP02', 'Lower-secondary geometry: four new notes', 'F2, F8', 'P1', '',
     ['26_Geometric_Constructions', '27_Geometric_Transformations', '28_Similarity_and_Trigonometric_Ratios',
      '29_Circle_Theorems'], 'Lower_Secondary_Geometry'),
    ('MATH-WP03', 'Money math: time and money (ป.2–ป.4), interest and the time value of money (ม.5)', 'F3, F4, F8', 'P2', '',
     ['25_Time_and_Money', '24_Interest_and_Time_Value_of_Money'], 'Money_Math'),
    ('MATH-WP04', 'Realign numbers and operations (Fundamental 01–09)', 'F6, F8', 'P1', '',
     ['01_Numbers_and_Numeration', '02_Arithmetic_Operations', '03_Factors_Multiples_and_Number_Theory', '04_Integers',
      '05_Fractions', '06_Decimals', '07_Rational_Numbers', '08_Percentages', '09_Ratios_and_Proportions'], 'Realign_Numbers'),
    ('MATH-WP05', 'Realign algebra, geometry and measurement (Fundamental 10–16)', 'F1, F2, F6, F8', 'P1', '',
     ['10_Patterns_and_Algebraic_Thinking', '11_Basic_Algebra', '12_Geometry_Shapes', '13_Measurement',
      '14_Area_and_Perimeter', '15_Volume_and_Surface_Area', '16_Coordinate_Plane'], 'Realign_Algebra_and_Geometry'),
    ('MATH-WP06', 'Realign data, chance and processes (Fundamental 17–20)', 'F5, F6, F8', 'P1', '',
     ['17_Sets', '18_Statistics_Data_Handling', '19_Probability', '20_Mathematical_Processes'], 'Realign_Data_and_Processes'),
    ('MATH-WP07', 'Advance metadata, year alignment and content patches', 'F4, F7, F8', 'P2',
     'MATH-WP03 claimed (file ownership settled)', [], 'Advance_Metadata_and_Years'),
    ('MATH-WP08', 'Baseline sync (body-of-knowledge) and README', 'F9', 'P3', 'all other WPs 🟦 Submitted or ✅', [],
     'Baseline_Sync'),
]

# audit marks per indicator (default ✅). value: (mark, evidence)
MARKS = {
    ('ค1.1', 'ม.1', 2): ('🟨', 'exponent laws only as 7 passing mentions in 02_Arithmetic_Operations; no lower-secondary treatment'),
    ('ค1.1', 'ม.2', 1): ('🟨', 'negative and zero exponents not taught below ม.4'),
    ('ค1.1', 'ม.5', 1): ('🟨', 'radicals and rational exponents: 0 hits for "กรณฑ์"/"rational exponent", 1 hit for a^(m/n) in 06'),
    ('ค1.2', 'ม.2', 1): ('🟨', 'polynomials only in Advance 03 (labelled ม.4); 1 passing hit in Fundamental'),
    ('ค1.2', 'ม.2', 2): ('🟨', 'factoring quadratics only in Advance 03'),
    ('ค1.2', 'ม.3', 1): ('🟨', 'higher-degree factoring only in Advance 03'),
    ('ค1.2', 'ม.3', 2): ('🟨', 'quadratic function/parabola: 2 hits in Fundamental 16; full treatment only in Advance 05/12'),
    ('ค1.3', 'ม.3', 1): ('🟨', 'linear inequalities: 6 hits in 11, placed at ม.2'),
    ('ค1.3', 'ม.3', 2): ('🟨', 'quadratic equations: 6 hits in 11, no dedicated section'),
    ('ค1.3', 'ม.3', 3): ('🟨', 'systems: 3 hits in 11; full treatment only in Advance 04 (labelled ม.4)'),
    ('ค1.3', 'ม.5', 1): ('🟨', 'simple and compound interest in 08 and 06; 0 hits for present value, future value, annuity'),
    ('ค2.1', 'ป.2', 1): ('🟨', 'time: scattered mentions in 13, no telling-time or duration section'),
    ('ค2.1', 'ป.3', 1): ('❌', 'money: 0 hits for บาท/สตางค์/coins outside 1 decimal example'),
    ('ค2.1', 'ป.3', 2): ('🟨', 'time and duration problems thin'),
    ('ค2.1', 'ป.4', 1): ('🟨', 'time problems thin'),
    ('ค2.2', 'ม.1', 1): ('🟨', 'constructions: 1 hit in 12; 0 hits for compass/straightedge/dynamic geometry'),
    ('ค2.2', 'ม.1', 2): ('❌', '2D-3D relationships (cross-sections, front/side/top views): 0 substantive hits'),
    ('ค2.2', 'ม.2', 1): ('🟨', 'constructions thin (see ม.1/1)'),
    ('ค2.2', 'ม.2', 3): ('❌', 'transformations (translation, reflection, rotation): 1 passing hit'),
    ('ค2.2', 'ม.3', 1): ('🟨', 'similar triangles: 2 hits in 12'),
    ('ค2.2', 'ม.3', 2): ('🟨', 'trigonometric ratios only in Advance 07 (labelled ม.4)'),
    ('ค2.2', 'ม.3', 3): ('❌', 'circle theorems: 0 hits in the whole Mathematics folder'),
    ('ค3.1', 'ม.2', 1): ('🟨', 'dot plot 0 hits, stem-and-leaf 1, histogram 5'),
    ('ค3.1', 'ม.3', 1): ('🟨', 'box plots only in Advance 19'),
}
OUT_MARKS = {
    ('พีชคณิต ม.5 G3', 2): ('❌', 'law of sines / law of cosines: 0 hits'),
}
