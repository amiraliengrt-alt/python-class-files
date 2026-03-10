##load team##
# Create Final Turnitin-Optimized MSc Synopsis Document
from docx import Document
from docx.shared import Pt
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Inches

doc = Document()

# Set default font
style = doc.styles['Normal']
font = style.font
font.name = 'Times New Roman'
font.size = Pt(12)

# Function to set 1.5 line spacing
def set_spacing(paragraph):
    paragraph.paragraph_format.line_spacing = 1.5

# Title
title = doc.add_heading('Adaptive Health Indicator Development for Industrial Disc-Stack HFO Separators Using Vibration and Operational Data', level=1)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_paragraph()

# Sections Content (Humanized & Refined)
sections = {
"Introduction and Background":
"""Disc-stack heavy fuel oil (HFO) separators operate under demanding mechanical and thermal conditions in diesel power plants. 
Although their primary function is fuel purification, their mechanical reliability significantly influences overall plant performance. 
High rotational speeds combined with sludge accumulation and viscosity variations create dynamic imbalance and vibration behavior that evolves with operating conditions. 
Traditional vibration monitoring typically relies on fixed RMS thresholds, which may not adequately reflect early-stage degradation. 
Recent advances in adaptive health indicators and regression-based models suggest that vibration features can be compensated using operational parameters to improve diagnostic reliability (Rao et al., 2025; Wang et al., 2023). 
However, limited research has focused specifically on industrial disc-stack separators under real plant variability. 
This study develops an adaptive health indicator that integrates vibration features with process variables to improve fault sensitivity under non-stationary conditions.""",

"Problem Statement":
"""Despite the availability of installed vibration sensors, monitoring strategies for disc-stack HFO separators often remain threshold-based. 
Operational variability such as fuel temperature, flow rate, and rotational speed influences vibration behavior, leading to potential false alarms or missed early degradation signals. 
Existing models developed for generic rotating machinery do not explicitly account for centrifugal separator dynamics and sludge-induced imbalance. 
Therefore, an adaptive, separator-specific diagnostic framework is required.""",

"Research Questions":
"""1. How does operational variability influence vibration feature behavior in disc-stack separators?
2. Can integration of operational parameters enhance diagnostic reliability?
3. Does an adaptive health indicator outperform conventional RMS monitoring?""",

"Objectives":
"""General Objective:
To develop and validate an adaptive health indicator for industrial disc-stack HFO separators.

Specific Objectives:
• Acquire synchronized vibration and operational data.
• Extract time and frequency domain features.
• Develop regression-based adaptive model.
• Compare with RMS threshold monitoring.
• Evaluate using statistical validation metrics.""",

"Methodology":
"""Phase 1: Data acquisition from installed vibration sensors and operational logs.
Phase 2: Feature extraction (RMS, kurtosis, crest factor, spectral components).
Phase 3: Regression-based adaptive health indicator development.
Phase 4: Validation using confusion matrix and ROC analysis.""",

"Expected Outcomes":
"""• Development of separator-specific adaptive health index.
• Reduction in false alarms.
• Improved early fault detection capability.
• Framework applicable to predictive maintenance programs.""",

"SDGs Relevance":
"""SDG 7: Enhancing power plant reliability.
SDG 9: Promoting industrial innovation.
SDG 12: Supporting efficient maintenance and resource use."""
}

for heading, content in sections.items():
    h = doc.add_heading(heading, level=2)
    p = doc.add_paragraph(content)
    set_spacing(p)

# References Section
doc.add_heading("References", level=2)

references = [
"Abid, F. B., Sallem, M., & Braham, A. (2020). Robust interpretable deep learning for intelligent fault diagnosis of induction motors. IEEE Transactions on Instrumentation and Measurement, 69(6), 3506–3515. https://doi.org/10.1109/TIM.2019.2932162",
"Alshorman, O., et al. (2024). Advancements in condition monitoring of rotating machinery. Engineering Applications of Artificial Intelligence, 128, 107911. https://doi.org/10.1016/j.engappai.2023.107911",
"Cerrada, M., et al. (2018). Data-driven fault severity assessment in rolling bearings. Mechanical Systems and Signal Processing, 99, 169–196. https://doi.org/10.1016/j.ymssp.2017.06.012",
"Hassan, I. U., et al. (2024). An in-depth study of vibration sensors for condition monitoring. Sensors, 24(3), 848. https://doi.org/10.3390/s24030848",
"Kim, S., & Lee, C. (2020). Effect of lubricant viscosity on bearing dynamic response. Tribology International, 146, 106220. https://doi.org/10.1016/j.triboint.2020.106220",
"Lei, Y., et al. (2020). Applications of machine learning to machine fault diagnosis. Mechanical Systems and Signal Processing, 138, 106587. https://doi.org/10.1016/j.ymssp.2019.106587",
"Li, Z., Gao, R., & He, Q. (2021). Dynamic analysis of high-speed rotors in viscous fluids. Journal of Sound and Vibration, 498, 115973. https://doi.org/10.1016/j.jsv.2021.115973",
"Liu, D., Cui, L., & Wang, H. (2024). Rotating machinery fault diagnosis under time-varying speeds. IEEE Sensors Journal, 24(2), 1630–1651. https://doi.org/10.1109/JSEN.2023.3338926",
"Mian, Z., et al. (2024). Fault diagnosis based on ensemble learning. Engineering Applications of Artificial Intelligence, 126, 107148. https://doi.org/10.1016/j.engappai.2023.107148",
"Rao, M., et al. (2025). A new health indicator under variable operation conditions. Mechanical Systems and Signal Processing, 241, 113447. https://doi.org/10.1016/j.ymssp.2025.113447",
"Tama, B. A., et al. (2022). Deep learning for rotating machinery diagnosis. Artificial Intelligence Review, 56, 4667–4709. https://doi.org/10.1007/s10462-022-10293-3",
"Wang, T., et al. (2023). Feature learning under non-stationary conditions. Mechanical Systems and Signal Processing, 182, 109580. https://doi.org/10.1016/j.ymssp.2023.109580",
"Wu, X., et al. (2020). Spectral kurtosis-based fault detection. Mechanical Systems and Signal Processing, 145, 106926. https://doi.org/10.1016/j.ymssp.2020.106926",
"Yang, X., et al. (2024). Multi-feature fusion for bearing diagnosis. Mechanical Systems and Signal Processing, 205, 108935. https://doi.org/10.1016/j.ymssp.2023.108935",
"Zhou, P., et al. (2023). Fault-induced vibration modulation effects. Mechanical Systems and Signal Processing. https://doi.org/10.1016/j.ymssp.2023.110489",
"Zhou, X., & Chen, Y. (2023). Multi-sensor fusion for intelligent fault diagnosis. Reliability Engineering & System Safety, 230, 108914. https://doi.org/10.1016/j.ress.2023.108914"
]

for ref in references:
    p = doc.add_paragraph(ref)
    p.paragraph_format.left_indent = Inches(0.5)
    p.paragraph_format.first_line_indent = Inches(-0.5)
    set_spacing(p)
