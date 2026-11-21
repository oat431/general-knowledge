"""Single source of truth for the science improvement plan:
home-note assignment of every core indicator, outcome-cell homes, Advance year labels, and work packages."""

# Note keys are vault basenames (unique across the vault). Paths are relative to the vault root.
F = 'Science/Fundamental/'
P = 'Science/Advance/Physics/'
C = 'Science/Advance/Chemistry/'
B = 'Science/Advance/Biology/'
E = 'Science/Advance/Earth Science/'
CS = 'Science/Advance/Computer Science/'
DT = 'Science/Advance/Design and Technology/'

NEW = {  # notes that do not exist yet: basename -> path
    '23_Algorithms_and_Programming': F, '24_Data_and_Information': F, '25_Digital_Safety_and_Media_Literacy': F,
    '01_Engineering_Design_and_Technology_Projects': DT, '24_Elasticity_and_Fluid_Mechanics': P,
    '21_Lab_Skills_Safety_and_Problem_Solving': C, '11_Celestial_Sphere_and_Timekeeping': E, '12_Geologic_Resources_and_Maps': E,
}

# (standard, grade, first, last, home note)
HOME = [
    # ว1.1
    ('ว1.1', 'ป.1', 1, 2, '07_Ecosystems'), ('ว1.1', 'ป.5', 1, 4, '07_Ecosystems'), ('ว1.1', 'ม.3', 1, 6, '07_Ecosystems'),
    ('ว1.1', 'ม.4', 1, 3, '16_Ecology'), ('ว1.1', 'ม.4', 4, 4, '17_Environmental_Science'),
    # ว1.2
    ('ว1.2', 'ป.1', 1, 2, '04_Human_Body_Systems'), ('ว1.2', 'ป.2', 1, 3, '05_Plants'), ('ว1.2', 'ป.3', 1, 4, '06_Animals'),
    ('ว1.2', 'ป.4', 1, 1, '05_Plants'), ('ว1.2', 'ป.6', 1, 5, '04_Human_Body_Systems'),
    ('ว1.2', 'ม.1', 1, 5, '03_Cells'), ('ว1.2', 'ม.1', 6, 18, '05_Plants'), ('ว1.2', 'ม.2', 1, 17, '04_Human_Body_Systems'),
    ('ว1.2', 'ม.4', 1, 1, '02_Cell_Membrane_and_Transport'), ('ว1.2', 'ม.4', 2, 4, '13_Human_Body_Systems'),
    ('ว1.2', 'ม.4', 5, 7, '14_Immune_System'), ('ว1.2', 'ม.4', 8, 12, '11_Plant_Biology'),
    # ว1.3
    ('ว1.3', 'ป.2', 1, 1, '02_Living_Things'), ('ว1.3', 'ป.4', 1, 4, '02_Living_Things'), ('ว1.3', 'ป.5', 1, 2, '08_Heredity_and_Evolution'),
    ('ว1.3', 'ม.3', 1, 8, '08_Heredity_and_Evolution'), ('ว1.3', 'ม.3', 9, 11, '02_Living_Things'),
    ('ว1.3', 'ม.4', 1, 1, '06_Molecular_Biology'), ('ว1.3', 'ม.4', 2, 4, '07_Genetics'), ('ว1.3', 'ม.4', 5, 5, '18_Biotechnology'),
    ('ว1.3', 'ม.4', 6, 6, '08_Evolution'),
    # ว2.1
    ('ว2.1', 'ป.1', 1, 2, '09_Matter_and_Properties'), ('ว2.1', 'ป.2', 1, 4, '09_Matter_and_Properties'),
    ('ว2.1', 'ป.3', 1, 2, '09_Matter_and_Properties'), ('ว2.1', 'ป.4', 1, 4, '09_Matter_and_Properties'),
    ('ว2.1', 'ป.5', 1, 2, '09_Matter_and_Properties'), ('ว2.1', 'ป.5', 3, 4, '11_Chemical_Reactions'),
    ('ว2.1', 'ป.6', 1, 1, '09_Matter_and_Properties'),
    ('ว2.1', 'ม.1', 1, 3, '10_Atoms_Elements_and_Compounds'), ('ว2.1', 'ม.1', 4, 6, '09_Matter_and_Properties'),
    ('ว2.1', 'ม.1', 7, 8, '10_Atoms_Elements_and_Compounds'), ('ว2.1', 'ม.1', 9, 10, '09_Matter_and_Properties'),
    ('ว2.1', 'ม.2', 1, 6, '09_Matter_and_Properties'),
    ('ว2.1', 'ม.3', 1, 2, '09_Matter_and_Properties'), ('ว2.1', 'ม.3', 3, 5, '11_Chemical_Reactions'),
    ('ว2.1', 'ม.3', 6, 6, '12_Acids_Bases_and_Salts'), ('ว2.1', 'ม.3', 7, 8, '11_Chemical_Reactions'),
    ('ว2.1', 'ม.5', 1, 4, '01_Atomic_Structure'), ('ว2.1', 'ม.5', 5, 7, '02_Periodic_Table'), ('ว2.1', 'ม.5', 8, 9, '03_Chemical_Bonding'),
    ('ว2.1', 'ม.5', 10, 11, '04_Intermolecular_Forces'), ('ว2.1', 'ม.5', 12, 12, '03_Chemical_Bonding'),
    ('ว2.1', 'ม.5', 13, 13, '06_Solutions'), ('ว2.1', 'ม.5', 14, 14, '14_Organic_Fundamentals'), ('ว2.1', 'ม.5', 15, 15, '17_Polymers'),
    ('ว2.1', 'ม.5', 16, 16, '16_Organic_Compounds_by_Functional_Group'), ('ว2.1', 'ม.5', 17, 17, '04_Intermolecular_Forces'),
    ('ว2.1', 'ม.5', 18, 19, '17_Polymers'), ('ว2.1', 'ม.5', 20, 20, '05_Stoichiometry'), ('ว2.1', 'ม.5', 21, 22, '12_Reaction_Kinetics'),
    ('ว2.1', 'ม.5', 23, 23, '13_Electrochemistry'), ('ว2.1', 'ม.5', 24, 25, '21_Nuclear_Physics'),
    # ว2.2
    ('ว2.2', 'ป.3', 1, 2, '13_Forces_and_Motion'), ('ว2.2', 'ป.3', 3, 4, '18_Electricity_and_Magnetism'),
    ('ว2.2', 'ป.4', 1, 3, '13_Forces_and_Motion'), ('ว2.2', 'ป.5', 1, 5, '13_Forces_and_Motion'),
    ('ว2.2', 'ป.6', 1, 1, '18_Electricity_and_Magnetism'), ('ว2.2', 'ม.1', 1, 1, '20_Weather_and_Climate'),
    ('ว2.2', 'ม.2', 1, 15, '13_Forces_and_Motion'),
    ('ว2.2', 'ม.5', 1, 1, '02_Kinematics'), ('ว2.2', 'ม.5', 2, 4, '03_Dynamics'), ('ว2.2', 'ม.5', 5, 5, '02_Kinematics'),
    ('ว2.2', 'ม.5', 6, 6, '03_Dynamics'), ('ว2.2', 'ม.5', 7, 8, '13_Magnetism'), ('ว2.2', 'ม.5', 9, 9, '14_Electromagnetic_Induction'),
    ('ว2.2', 'ม.5', 10, 10, '22_Particle_Physics'),
    # ว2.3
    ('ว2.3', 'ป.1', 1, 1, '17_Sound'), ('ว2.3', 'ป.2', 1, 2, '16_Light'), ('ว2.3', 'ป.3', 1, 1, '14_Energy'),
    ('ว2.3', 'ป.3', 2, 3, '18_Electricity_and_Magnetism'), ('ว2.3', 'ป.4', 1, 1, '16_Light'), ('ว2.3', 'ป.5', 1, 5, '17_Sound'),
    ('ว2.3', 'ป.6', 1, 6, '18_Electricity_and_Magnetism'), ('ว2.3', 'ป.6', 7, 8, '16_Light'),
    ('ว2.3', 'ม.1', 1, 7, '15_Heat_and_Temperature'), ('ว2.3', 'ม.2', 1, 6, '14_Energy'),
    ('ว2.3', 'ม.3', 1, 9, '18_Electricity_and_Magnetism'), ('ว2.3', 'ม.3', 10, 21, '16_Light'),
    ('ว2.3', 'ม.5', 1, 1, '21_Nuclear_Physics'), ('ว2.3', 'ม.5', 2, 2, '12_Electric_Circuits'), ('ว2.3', 'ม.5', 3, 4, '08_Waves'),
    ('ว2.3', 'ม.5', 5, 8, '09_Sound'), ('ว2.3', 'ม.5', 9, 10, '16_Light_and_Optics'), ('ว2.3', 'ม.5', 11, 12, '15_Electromagnetic_Waves'),
    # ว3.1
    ('ว3.1', 'ป.1', 1, 2, '21_Solar_System_and_Astronomy'), ('ว3.1', 'ป.3', 1, 3, '21_Solar_System_and_Astronomy'),
    ('ว3.1', 'ป.4', 1, 3, '21_Solar_System_and_Astronomy'), ('ว3.1', 'ป.5', 1, 2, '21_Solar_System_and_Astronomy'),
    ('ว3.1', 'ป.6', 1, 2, '21_Solar_System_and_Astronomy'), ('ว3.1', 'ม.3', 1, 4, '21_Solar_System_and_Astronomy'),
    ('ว3.1', 'ม.6', 1, 7, '23_Astrophysics_and_Cosmology'), ('ว3.1', 'ม.6', 8, 10, '09_Solar_System_and_Astronomy'),
    # ว3.2
    ('ว3.2', 'ป.1', 1, 1, '19_Rocks_Minerals_Soil'), ('ว3.2', 'ป.2', 1, 2, '19_Rocks_Minerals_Soil'),
    ('ว3.2', 'ป.3', 1, 4, '20_Weather_and_Climate'), ('ว3.2', 'ป.5', 1, 5, '20_Weather_and_Climate'),
    ('ว3.2', 'ป.6', 1, 3, '19_Rocks_Minerals_Soil'), ('ว3.2', 'ป.6', 4, 5, '20_Weather_and_Climate'),
    ('ว3.2', 'ป.6', 6, 7, '19_Rocks_Minerals_Soil'), ('ว3.2', 'ป.6', 8, 9, '20_Weather_and_Climate'),
    ('ว3.2', 'ม.1', 1, 7, '20_Weather_and_Climate'), ('ว3.2', 'ม.2', 1, 3, '14_Energy'), ('ว3.2', 'ม.2', 4, 7, '19_Rocks_Minerals_Soil'),
    ('ว3.2', 'ม.2', 8, 9, '20_Weather_and_Climate'), ('ว3.2', 'ม.2', 10, 10, '19_Rocks_Minerals_Soil'),
    ('ว3.2', 'ม.6', 1, 3, '02_Plate_Tectonics'), ('ว3.2', 'ม.6', 4, 6, '03_Earthquakes_and_Volcanoes'),
    ('ว3.2', 'ม.6', 7, 10, '06_Weather_and_Climate'), ('ว3.2', 'ม.6', 11, 12, '07_Oceanography'),
    ('ว3.2', 'ม.6', 13, 13, '10_Climate_Change_and_Environment'), ('ว3.2', 'ม.6', 14, 14, '06_Weather_and_Climate'),
    # ว4.1
    ('ว4.1', 'ม.1', 1, 5, '22_Technology_and_Engineering'), ('ว4.1', 'ม.2', 1, 5, '22_Technology_and_Engineering'),
    ('ว4.1', 'ม.3', 1, 5, '22_Technology_and_Engineering'),
    ('ว4.1', 'ม.4', 1, 5, '01_Engineering_Design_and_Technology_Projects'), ('ว4.1', 'ม.5', 1, 1, '01_Engineering_Design_and_Technology_Projects'),
    # ว4.2 (ป.1-ม.3 split across the three new Fundamental notes)
    ('ว4.2', 'ป.1', 1, 3, '23_Algorithms_and_Programming'), ('ว4.2', 'ป.1', 4, 4, '24_Data_and_Information'), ('ว4.2', 'ป.1', 5, 5, '25_Digital_Safety_and_Media_Literacy'),
    ('ว4.2', 'ป.2', 1, 2, '23_Algorithms_and_Programming'), ('ว4.2', 'ป.2', 3, 3, '24_Data_and_Information'), ('ว4.2', 'ป.2', 4, 4, '25_Digital_Safety_and_Media_Literacy'),
    ('ว4.2', 'ป.3', 1, 2, '23_Algorithms_and_Programming'), ('ว4.2', 'ป.3', 3, 4, '24_Data_and_Information'), ('ว4.2', 'ป.3', 5, 5, '25_Digital_Safety_and_Media_Literacy'),
    ('ว4.2', 'ป.4', 1, 2, '23_Algorithms_and_Programming'), ('ว4.2', 'ป.4', 3, 4, '24_Data_and_Information'), ('ว4.2', 'ป.4', 5, 5, '25_Digital_Safety_and_Media_Literacy'),
    ('ว4.2', 'ป.5', 1, 2, '23_Algorithms_and_Programming'), ('ว4.2', 'ป.5', 3, 4, '24_Data_and_Information'), ('ว4.2', 'ป.5', 5, 5, '25_Digital_Safety_and_Media_Literacy'),
    ('ว4.2', 'ป.6', 1, 2, '23_Algorithms_and_Programming'), ('ว4.2', 'ป.6', 3, 3, '24_Data_and_Information'), ('ว4.2', 'ป.6', 4, 4, '25_Digital_Safety_and_Media_Literacy'),
    ('ว4.2', 'ม.1', 1, 2, '23_Algorithms_and_Programming'), ('ว4.2', 'ม.1', 3, 3, '24_Data_and_Information'), ('ว4.2', 'ม.1', 4, 4, '25_Digital_Safety_and_Media_Literacy'),
    ('ว4.2', 'ม.2', 1, 2, '23_Algorithms_and_Programming'), ('ว4.2', 'ม.2', 3, 3, '24_Data_and_Information'), ('ว4.2', 'ม.2', 4, 4, '25_Digital_Safety_and_Media_Literacy'),
    ('ว4.2', 'ม.3', 1, 1, '23_Algorithms_and_Programming'), ('ว4.2', 'ม.3', 2, 2, '24_Data_and_Information'), ('ว4.2', 'ม.3', 3, 4, '25_Digital_Safety_and_Media_Literacy'),
    ('ว4.2', 'ม.4', 1, 1, '01_Computational_Thinking'), ('ว4.2', 'ม.5', 1, 1, '10_Databases'), ('ว4.2', 'ม.6', 1, 1, '12_Digital_Citizenship'),
]

# additional outcome cells (subject, grade, group) -> notes that serve it (all must declare it in `outcomes:`)
OUT_HOME = {
    'ชีววิทยา ม.4 G1': ['01_Cell_Biology', '02_Cell_Membrane_and_Transport', '03_Biomolecules', '04_Cell_Energy', '05_Cell_Division'],
    'ชีววิทยา ม.4 G2': ['06_Molecular_Biology', '07_Genetics', '08_Evolution', '18_Biotechnology'],
    'ชีววิทยา ม.6 G2': ['09_Diversity_of_Life', '10_Microbiology'],
    'ชีววิทยา ม.5 G3': ['11_Plant_Biology'],
    'ชีววิทยา ม.5 G4': ['12_Animal_Biology', '13_Human_Body_Systems', '14_Immune_System'],
    'ชีววิทยา ม.6 G4': ['12_Animal_Biology', '13_Human_Body_Systems', '15_Human_Reproduction_and_Development', '19_Behavioral_Biology'],
    'ชีววิทยา ม.6 G5': ['16_Ecology', '17_Environmental_Science'],
    'เคมี ม.4 G1': ['01_Atomic_Structure', '02_Periodic_Table', '03_Chemical_Bonding', '04_Intermolecular_Forces'],
    'เคมี ม.5 G1': ['07_Gases'],
    'เคมี ม.6 G1': ['14_Organic_Fundamentals', '15_Organic_Reactions', '16_Organic_Compounds_by_Functional_Group', '17_Polymers'],
    'เคมี ม.4 G2': ['05_Stoichiometry'],
    'เคมี ม.5 G2': ['08_Acids_and_Bases', '09_Chemical_Equilibrium', '10_Ionic_Equilibrium', '12_Reaction_Kinetics', '13_Electrochemistry'],
    'เคมี ม.4 G3': ['05_Stoichiometry', '06_Solutions', '21_Lab_Skills_Safety_and_Problem_Solving'],
    'เคมี ม.6 G3': ['21_Lab_Skills_Safety_and_Problem_Solving', '20_Industrial_and_Applied_Chemistry'],
    'ฟิสิกส์ ม.4 G1': ['01_Measurement_and_Scientific_Method', '02_Kinematics', '03_Dynamics', '04_Work_Energy_and_Power', '05_Momentum', '06_Rotational_Motion'],
    'ฟิสิกส์ ม.5 G2': ['07_Oscillations', '08_Waves', '09_Sound', '16_Light_and_Optics', '17_Wave_Optics'],
    'ฟิสิกส์ ม.5 G3': ['11_Electrostatics', '12_Electric_Circuits'],
    'ฟิสิกส์ ม.6 G3': ['13_Magnetism', '14_Electromagnetic_Induction', '15_Electromagnetic_Waves'],
    'ฟิสิกส์ ม.6 G4': ['10_Heat_and_Thermodynamics', '19_Quantum_Physics', '20_Atomic_Physics', '21_Nuclear_Physics', '22_Particle_Physics', '24_Elasticity_and_Fluid_Mechanics'],
    'โลก ม.4 G1': ['01_Minerals_and_Rocks', '02_Plate_Tectonics', '03_Earthquakes_and_Volcanoes', '04_Weathering_and_Erosion', '05_Earth_History', '12_Geologic_Resources_and_Maps'],
    'โลก ม.5 G2': ['06_Weather_and_Climate', '07_Oceanography', '08_Water_Cycle_and_Hydrology', '10_Climate_Change_and_Environment'],
    'โลก ม.6 G3': ['09_Solar_System_and_Astronomy', '11_Celestial_Sphere_and_Timekeeping'],
}
ENRICHMENT = {  # Advance notes with no official outcome cell; keep them, declare `outcomes: []` and `enrichment: true`
    '18_Special_Relativity': 'Physics', '23_Astrophysics_and_Cosmology': 'Physics (serves core ว3.1 ม.6)', '11_Thermochemistry': 'Chemistry',
    '18_Biochemistry': 'Chemistry (2560 moved biomolecules to Biology)', '19_Qualitative_Analysis': 'Chemistry', '20_Bioethics': 'Biology',
}

# vault year labels: subject digit S in ว3S1/ว3S2/ว3S3
SUBJ_DIGIT = {'ฟิสิกส์': '0', 'เคมี': '1', 'ชีววิทยา': '2', 'โลก': '4'}
YEAR_DIGIT = {'ม.4': '1', 'ม.5': '2', 'ม.6': '3'}

WP = [  # id, title, findings, priority, depends, owned notes (basenames), extra files
    ('SCI-WP01', 'Computing Science for ป.1–ม.3', 'F1, F2', 'P1', '', ['23_Algorithms_and_Programming', '24_Data_and_Information', '25_Digital_Safety_and_Media_Literacy'], []),
    ('SCI-WP02', 'Design and Technology (ม.1–ม.5)', 'F3, F4', 'P1', '', ['22_Technology_and_Engineering', '01_Engineering_Design_and_Technology_Projects'], []),
    ('SCI-WP03', 'Physics: Elasticity and Fluid Mechanics', 'F5', 'P2', '', ['24_Elasticity_and_Fluid_Mechanics'], []),
    ('SCI-WP04', 'Chemistry: Lab Skills, Safety and Problem Solving', 'F6', 'P2', '', ['21_Lab_Skills_Safety_and_Problem_Solving'], []),
    ('SCI-WP05', 'Earth: Celestial Sphere and Timekeeping', 'F7', 'P2', '', ['11_Celestial_Sphere_and_Timekeeping'], []),
    ('SCI-WP06', 'Earth: Geologic Resources and Maps', 'F8', 'P2', '', ['12_Geologic_Resources_and_Maps'], []),
    ('SCI-WP07', 'Biology: Origin of Life and Dichotomous Keys', 'F9, F15 (one note)', 'P3', '', ['09_Diversity_of_Life'], []),
    ('SCI-WP08', 'Fundamental realignment: Life Science (02–08)', 'F14, F10, F11', 'P1', '', ['02_Living_Things', '03_Cells', '04_Human_Body_Systems', '05_Plants', '06_Animals', '07_Ecosystems', '08_Heredity_and_Evolution'], []),
    ('SCI-WP09', 'Fundamental realignment: Chemistry (09–12)', 'F14, F10, F11', 'P1', '', ['09_Matter_and_Properties', '10_Atoms_Elements_and_Compounds', '11_Chemical_Reactions', '12_Acids_Bases_and_Salts'], []),
    ('SCI-WP10', 'Fundamental realignment: Physics (13–18)', 'F14, F10, F11', 'P1', '', ['13_Forces_and_Motion', '14_Energy', '15_Heat_and_Temperature', '16_Light', '17_Sound', '18_Electricity_and_Magnetism'], []),
    ('SCI-WP11', 'Fundamental realignment: Earth, Space and Process Skills (01, 19–21)', 'F14, F10, F11', 'P1', '', ['01_Scientific_Method', '19_Rocks_Minerals_Soil', '20_Weather_and_Climate', '21_Solar_System_and_Astronomy'], []),
    ('SCI-WP12', 'Advance metadata and year alignment', 'F15, F11, F12, F10', 'P2', 'SCI-WP03 to SCI-WP07 claimed first (file ownership)', [], []),
    ('SCI-WP13', 'Baseline sync (body-of-knowledge) and README', 'F12, F13', 'P3', 'all other WPs 🟦', [], []),
]
