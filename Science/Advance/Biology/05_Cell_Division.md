---
tags:
  - biology
  - advance
  - cell-division
  - mitosis
  - meiosis
  - ipst
source: "IPST (สสวท.) Biology Curriculum B.E. 2551 (2008, revised 2560/2017)"
created: 2026-07-30
updated: 2026-11-25
course_codes: ["ว321"]
standards: []
outcomes: ["ชีววิทยา ม.4 G1"]
---

# Cell Division: การแบ่งเซลล์

> *"Every cell is the offspring of a pre-existing cell."* (Rudolf Virchow)

Cell division (การแบ่งเซลล์) is the process by which a parent cell divides into two or more daughter cells. In eukaryotes, there are two main types: mitosis (ไมโทซิส) produces two genetically identical daughter cells for growth and repair, while meiosis (ไมโอซิส) produces four genetically unique haploid gametes for sexual reproduction. Both types are preceded by DNA replication during the S phase of the cell cycle (วัฏจักรเซลล์).

The cell cycle is tightly regulated by checkpoints and cyclin-dependent kinases. Errors in cell division can lead to chromosomal abnormalities (ความผิดปกติของโครโมโซม) and cancer (มะเร็ง). Understanding cell division is fundamental to genetics, developmental biology, and medicine.

---

## 1 | Course Coverage

### ม.4 (ว321)

| Semester | Scope | Key Skills |
|---|---|---|
| **Semester 1** | Cell cycle, mitosis phases, cytokinesis | Microscopy of onion root tip, mitosis slide preparation |
| **Semester 2** | Meiosis I and II, crossing over, comparison of mitosis and meiosis, cancer biology | Karyotype analysis, modeling crossing over |

---

## 2 | Key Terminology

| Thai | English | Symbol/Notes |
|---|---|---|
| วัฏจักรเซลล์ | Cell cycle | G1, S, G2, M phases |
| การแบ่งเซลล์แบบไมโทซิส | Mitosis | 2 identical diploid cells |
| การแบ่งเซลล์แบบไมโอซิส | Meiosis | 4 unique haploid cells |
| โครมาติด | Chromatid | One copy of replicated chromosome |
| โครโมโซม | Chromosome | Condensed DNA + proteins |
| เซนโทรเมียร์ | Centromere | Joins sister chromatids |
| โฮโมโลกัส | Homologous | Matching chromosome pair |
| ดิพลอยด์ | Diploid (2n) | Two sets of chromosomes |
| แฮพลอยด์ | Haploid (n) | One set of chromosomes |
| ครอสซิงโอเวอร์ | Crossing over | Exchange between homologs |
| การจัดเรียงตัวอิสระ | Independent assortment | Random alignment at metaphase I |
| จุดตรวจสอบ | Checkpoint | Cell cycle quality control |
| ไซโทไคนีซิส | Cytokinesis | Cytoplasm division |
| มะเร็ง | Cancer | Uncontrolled cell division |

---

## 3 | Key Concepts

### 3.1 The Cell Cycle (วัฏจักรเซลล์)

The cell cycle consists of interphase (ระยะอินเทอร์เฟส) and the mitotic phase (ระยะไมโทติก):

**Interphase (90% of cycle):**
- **G1 phase (ระยะ G1):** Cell growth; organelle duplication; protein synthesis. The cell performs its normal functions. Restriction point (จุดตรวจสอบ G1), cell commits to division.
- **S phase (ระยะ S):** DNA replication; each chromosome is duplicated to form two sister chromatids joined at the centromere (เซนโทรเมียร์). Histone proteins are also synthesized.
- **G2 phase (ระยะ G2):** Preparation for mitosis; organelle duplication continues; proteins for spindle formation are synthesized. G2/M checkpoint ensures DNA replication is complete and undamaged.

**M Phase:** Mitosis + cytokinesis.

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#19362D','primaryTextColor':'#CDD3D1','primaryBorderColor':'#1FB854','lineColor':'#1FB854','background':'#1B1717','mainBkg':'#19362D','clusterBkg':'#161212','edgeLabelBackground':'#161212','titleColor':'#1FB854','fontSize':'14px'}}}%%
flowchart TD
    CYCLE["Cell Cycle"] --> INTER["Interphase"]
    CYCLE --> M["M Phase"]
    INTER --> G1["G1 Growth"]
    INTER --> S["S DNA Replication"]
    INTER --> G2["G2 Preparation"]
    M --> MITOSIS["Mitosis"]
    M --> CYTO["Cytokinesis"]
    MITOSIS --> P["Prophase"]
    MITOSIS --> META["Metaphase"]
    MITOSIS --> ANA["Anaphase"]
    MITOSIS --> T["Telophase"]
```

**Cell Cycle Checkpoints:**
1. **G1/S checkpoint:** Checks cell size, nutrients, DNA damage. Key regulators: p53 (tumor suppressor), cyclin-CDK complexes.
2. **G2/M checkpoint:** Ensures DNA replication is complete and undamaged.
3. **Spindle checkpoint (Metaphase):** Ensures all chromosomes are properly attached to spindle fibers.

### 3.2 Mitosis (ไมโทซิส)

Produces two daughter cells genetically identical to the parent. Occurs in somatic cells (เซลล์โซมาติก) for growth, repair, and asexual reproduction.

**Prophase (โพรเฟส):** Chromatin condenses into visible chromosomes. Each chromosome consists of two sister chromatids. Centrioles move to opposite poles (in animal cells). Spindle fibers (เส้นใยแกนหมุน) begin to form from centrosomes. Nuclear envelope begins to break down.

**Metaphase (เมตาเฟส):** Chromosomes align at the cell's equator (metaphase plate / แผ่นเมตาเฟส). Spindle fibers attach to kinetochores at the centromeres.

**Anaphase (แอนาเฟส):** Sister chromatids separate at the centromere. Spindle fibers pull each chromatid (now called a daughter chromosome) to opposite poles. The cell elongates.

**Telophase (เทโลเฟส):** Chromosomes decondense. Nuclear envelopes reform around each set of chromosomes. Nucleoli reappear. Spindle fibers disassemble.

**Cytokinesis (ไซโทไคนีซิส):** Division of the cytoplasm.
- In animal cells: Cleavage furrow (ร่องแบ่ง) forms by actin-myosin contraction.
- In plant cells: Cell plate (แผ่นเซลล์) forms from vesicles at the center, eventually becoming a new cell wall.

### 3.3 Meiosis (ไมโอซิส)

Produces four genetically unique haploid (แฮพลอยด์, n) cells from one diploid (ดิพลอยด์, 2n) parent cell. Essential for sexual reproduction and genetic diversity.

**Meiosis I (Reductional Division, การแบ่งแบบลดจำนวน):**

- **Prophase I (โพรเฟส I):** The longest and most complex phase.
  - *Leptotene:* Chromosomes begin to condense.
  - *Zygotene:* Homologous chromosomes (โฮโมโลกัส) pair up in synapsis (ซินแนปซิส), forming bivalents (tetrad / เททระด).
  - *Pachytene:* **Crossing over (ครอสซิงโอเวอร์)** occurs, homologous chromosomes exchange segments at chiasmata (ไคแอสมาตา). This creates new allele combinations on chromosomes.
  - *Diplotene:* Homologs begin to separate but remain connected at chiasmata.
  - *Diakinesis:* Maximum condensation; nuclear envelope breaks down.

- **Metaphase I:** Homologous pairs (bivalents) align at the metaphase plate. The orientation of each pair is random; this is **independent assortment (การจัดเรียงตัวอิสระ)**, which generates $2^n$ possible combinations (where n = haploid number). For humans: $2^{23} = 8{,}388{,}608$ combinations.

- **Anaphase I:** Homologous chromosomes separate (NOT sister chromatids). One homolog goes to each pole. This is the reductional step, chromosome number is halved.

- **Telophase I and Cytokinesis:** Two haploid cells form, each with one set of chromosomes (still consisting of two sister chromatids).

**Meiosis II (Equational Division, การแบ่งแบบเท่ากัน):**
- Essentially identical to mitosis.
- **Prophase II:** Chromosomes condense; spindle forms.
- **Metaphase II:** Chromosomes align individually at the metaphase plate.
- **Anaphase II:** Sister chromatids separate.
- **Telophase II:** Four unique haploid daughter cells are produced.

### 3.4 Sources of Genetic Variation

1. **Crossing over (ครอสซิงโอเวอร์):** During prophase I, homologous chromosomes exchange segments, creating recombinant chromosomes.
2. **Independent assortment (การจัดเรียงตัวอิสระ):** Random alignment of homologous pairs at metaphase I.
3. **Random fertilization (การปฏิสนธิแบบสุ่ม):** Any sperm can fertilize any egg, $2^{23} \times 2^{23} = 70$ trillion possible combinations in humans.

### 3.5 Mitosis vs Meiosis Comparison

| Feature | Mitosis | Meiosis |
|---|---|---|
| Divisions | 1 | 2 |
| Daughter cells | 2 diploid (2n) | 4 haploid (n) |
| Genetic identity | Identical to parent | Genetically unique |
| Crossing over | No | Yes (prophase I) |
| Homolog pairing | No | Yes (synapsis) |
| Function | Growth, repair | Gamete production |

### 3.6 Cancer Biology (ชีววิทยามะเร็ง)

Cancer results from uncontrolled cell division due to mutations in genes that regulate the cell cycle:

- **Proto-oncogenes (โพรโต-ออนโคยีน):** Normal genes that promote cell growth. When mutated, they become **oncogenes (ออนโคยีน)**, stuck in the "on" position, driving excessive proliferation. Analogous to a stuck accelerator.
- **Tumor suppressor genes (ยีนยับยั้งเนื้องอก):** Genes that inhibit cell division or promote apoptosis. When mutated, cells divide without restraint. Examples: **p53** (guardian of the genome), **Rb** (retinoblastoma protein). Analogous to broken brakes.

Multiple mutations (typically 5-10) are required for a normal cell to become cancerous; this is why cancer incidence increases with age.

---

## 4 | Common Problem Types

### Type 1: Chromosome Count
> A human cell has 46 chromosomes. After meiosis I, how many chromosomes does each daughter cell have? After meiosis II?

**Solution:**
- After meiosis I: Each daughter cell has **23 chromosomes** (each consisting of 2 sister chromatids). This is the reductional division, homologous pairs separate.
- After meiosis II: Each of the 4 cells has **23 chromosomes** (each consisting of 1 chromatid). Sister chromatids separated.

### Type 2: Genetic Variation Calculation
> An organism has 3 pairs of chromosomes (2n = 6). How many possible chromosome combinations in gametes from independent assortment alone?

**Solution:**
$$2^n = 2^3 = 8 \text{ possible combinations}$$
These are: all paternal, all maternal, and all mixed combinations of the 3 pairs.

### Type 3: Identifying Mitosis Phases
> In a microscope slide, you see chromosomes aligned at the cell equator, each consisting of two chromatids. What phase is this?

**Solution:** This is **metaphase (เมตาเฟส)**. Key evidence: chromosomes at the equator (metaphase plate), sister chromatids still joined at centromere. If this were metaphase II of meiosis, the cell would be haploid.

---

## 5 | Cross-Links

- [[01_Cell_Biology]]: organelles involved in division
- [[06_Molecular_Biology]]: DNA replication before mitosis
- [[07_Genetics]]: meiosis and inheritance patterns
- [[04_Cell_Energy]]: ATP for cell division processes
