README.md
# Reflexive Meta-Analysis of ChatGPT Responses

This repository accompanies the study **“Reflexive Meta-Analysis of ChatGPT Responses: Mapping Cognitive and Structural Deficits in Large Language Models.”**  
It provides complete datasets, scripts, and documentation to ensure full reproducibility of all analytical stages reported in the manuscript.

---

## 📘 Overview

This project implements a **hybrid reflexive–empirical framework** that combines:
- **Qualitative coding** of human-authored and ChatGPT-generated texts,  
- **Empirical validation** through digit bias and prompt variation experiments, and  
- **Reflexive synthesis** of structural, cognitive, and epistemic limitations of LLMs.

The workflow treats ChatGPT as both a *data source* and a *discursive lens*, enabling systematic evaluation of how the model frames, reproduces, or omits critical reasoning across thematic domains.

---

## 🧠 Study Structure

| Stage | Description |
|--------|-------------|
| **1. Corpus Construction** | Collection of 1,016 scholarly records using transparent Boolean search queries across Scopus, Web of Science, arXiv, SSRN, and Google Scholar. |
| **2. Reflexive Sampling** | Generation of 112 ChatGPT responses using controlled prompt protocols (v4–v4-turbo). |
| **3. Comparative Thematic Coding** | Cross-analysis of human vs. AI texts using a unified codebook of 10 themes. |
| **4. Quantitative Analysis** | Digit-bias and prompt-variance tests to examine cognitive stability. |
| **5. Taxonomy Development** | Seven-domain model of ChatGPT’s structural and cognitive challenges. |
| **6. Visualization and Reporting** | Production of figures, tables, and reproducibility logs. |

---

## 🧩 Repository Contents
REFLEXIVE-META-ANALYSIS-OF-CHATGPT-RESPONSES/
│
├── data/
│ ├── LLM.csv
│ ├── benchmark_results.csv
│ ├── thematic_codes.csv
│ ├── digit_bias_data.csv
│ └── prompt_variation_data.csv
│
├── scripts/
│ ├── preprocess_corpus.py
│ ├── digit_bias_analysis.py
│ ├── reflexive_analysis.ipynb
│ ├── prompt_variance.ipynb
│ └── visualization_tools.py
│
├── supplementary/
│ ├── Supplementary_Materials.docx
│ ├── Appendix_A4_SearchQueries.csv
│ └── Transparency_Log.pdf
│
└── README.md


---

## 🔍 Reproducibility Framework

### Data Access
All primary and derived datasets (e.g., **LLM.csv**) are open-access and documented.  
Each record includes:
- `Source`  
- `Title`  
- `Authors`  
- `Year`  
- `Venue`  
- `DOI`  
- `URL`  
- `QueryTerm`

### Reproduction Steps
1. Clone the repository:
   ```bash
   git clone https://github.com/styleest/REFLEXIVE-META-ANALYSIS-OF-CHATGPT-RESPONSES.git
   cd REFLEXIVE-META-ANALYSIS-OF-CHATGPT-RESPONSES


Run preprocessing:

python scripts/preprocess_corpus.py


Open Jupyter notebooks for analysis:

prompt_variance.ipynb

reflexive_analysis.ipynb

Recreate visualizations:

python scripts/visualization_tools.py

🧮 Analysis Components
Component	Description
Digit Bias	Detects overrepresented numerical tokens (e.g., "7" bias).
Prompt Variance	Quantifies response variation across paraphrased prompts.
Reflexive Coding	Evaluates how ChatGPT self-reports or obscures limitations.
Taxonomy Mapping	Generates a seven-domain structure of LLM challenges.
🧭 Methodological Transparency

All methodological steps align with Section 3.2.4 and Appendix A.4 of the manuscript.
They include:

Database coverage and Boolean queries

Inclusion/exclusion criteria

Screening and deduplication

Keyword frequency summaries

Reproducibility validation logs

Cross-references:

For full procedural transparency, see the “Supplementary Materials” folder and the dataset LLM.csv.

📈 Figures and Visualization

Figures were redrawn in high-resolution and redesigned for academic presentation quality.
Taxonomy visualizations (Figure 5 onward) employ layered circular layouts to illustrate the interconnections among structural, cognitive, and ethical domains.

🧑‍🔬 Citation

If you use or reference this repository, please cite as:

Omolara, E. A. (2025). Reflexive Meta-Analysis of ChatGPT Responses: Mapping Cognitive and Structural Deficits in Large Language Models. GitHub Repository.
https://github.com/styleest/REFLEXIVE-META-ANALYSIS-OF-CHATGPT-RESPONSES

🪶 License

This work is released under the Creative Commons Attribution 4.0 International (CC BY 4.0) license.
You are free to share and adapt the materials with appropriate attribution.

🧾 Contact

For inquiries, correspondence, or academic collaboration:
Esther Abiodun Omolara
📧 Email: [styleest2011@gmail.com]

