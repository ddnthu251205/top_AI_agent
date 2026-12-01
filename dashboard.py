from __future__ import annotations
from pathlib import Path
from typing import Dict, Tuple

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import plotly.io as pio
import streamlit as st

# =========================================================
# 1. CẤU HÌNH ỨNG DỤNG
# =========================================================
st.set_page_config(
    page_title="AI Agent Investment DSS",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
        :root {
            --page-bg: #F8FAFC;
            --surface: #FFFFFF;
            --surface-soft: #EFF6FF;
            --sidebar-bg: #EEF4FB;
            --border: #D7E2EE;
            --text: #0F172A;
            --muted: #64748B;
            --primary: #2563EB;
            --primary-dark: #1D4ED8;
            --accent: #0EA5E9;
        }

        .stApp {
            background: var(--page-bg);
            color: var(--text);
        }
        .main .block-container {
            padding-top: 1.2rem;
            padding-bottom: 2rem;
            max-width: 96%;
        }
        h1 {
            color: #0F2B4D !important;
            font-size: 2.15rem !important;
            font-weight: 800 !important;
        }
        h2 {
            color: #163A63 !important;
            font-size: 1.55rem !important;
            font-weight: 750 !important;
            margin-top: 1.3rem;
        }
        h3, h4 {
            color: #1E3A5F !important;
            font-weight: 700 !important;
        }
        h3 {font-size: 1.15rem !important;}
        .stMarkdown, .stMarkdown p, .stMarkdown li,
        [data-testid="stCaptionContainer"], [data-testid="stWidgetLabel"] {
            color: var(--text) !important;
        }
        .stMarkdown p, .stMarkdown li {
            font-size: 1rem;
            line-height: 1.55;
        }
        /* Ghi chú/diễn giải dưới biểu đồ và bảng: tăng tương phản để dễ đọc */
        [data-testid="stCaptionContainer"] {
            background: #F8FAFC;
            border: 1px solid #D7E2EE;
            border-left: 4px solid #2563EB;
            border-radius: 8px;
            padding: 0.72rem 0.95rem;
            margin: 0.45rem 0 0.9rem 0;
            min-height: 68px;
            display: flex;
            align-items: center;
            box-sizing: border-box;
        }
        [data-testid="stCaptionContainer"] > div {
            width: 100%;
        }
        [data-testid="stCaptionContainer"] p {
            color: #334155 !important;
            font-size: 0.98rem !important;
            font-weight: 650 !important;
            line-height: 1.55 !important;
            opacity: 1 !important;
            margin: 0 !important;
        }
        /* Caption trong sidebar giữ kiểu gọn, không đóng khung */
        [data-testid="stSidebar"] [data-testid="stCaptionContainer"] {
            background: transparent;
            border: 0;
            padding: 0;
            margin: 0.25rem 0 0.8rem 0;
            min-height: 0;
            display: block;
        }
        [data-testid="stSidebar"] [data-testid="stCaptionContainer"] p {
            color: #64748B !important;
            font-size: 0.92rem !important;
            font-weight: 520 !important;
            line-height: 1.5 !important;
        }

        /* Sidebar sáng, tương phản rõ */
        [data-testid="stSidebar"] {
            background: var(--sidebar-bg);
            border-right: 1px solid var(--border);
        }
        [data-testid="stSidebar"] h1,
        [data-testid="stSidebar"] h2,
        [data-testid="stSidebar"] h3,
        [data-testid="stSidebar"] p,
        [data-testid="stSidebar"] label,
        [data-testid="stSidebar"] span,
        [data-testid="stSidebar"] div {
            color: #17324D;
        }
        [data-testid="stSidebar"] [data-baseweb="select"] > div,
        [data-testid="stSidebar"] [data-baseweb="input"] > div,
        [data-testid="stSidebar"] input {
            background: #FFFFFF !important;
            color: #0F172A !important;
            border-color: #C9D7E6 !important;
        }
        [data-testid="stSidebar"] [role="radiogroup"] label {
            color: #17324D !important;
        }
        [data-testid="stSidebar"] hr {
            border-color: #CBD8E6 !important;
        }

        /* KPI, bảng và các khối hệ thống */
        div[data-testid="stMetric"] {
            background: var(--surface);
            border: 1px solid var(--border);
            padding: 0.8rem;
            border-radius: 12px;
            box-shadow: 0 2px 10px rgba(30, 64, 175, 0.06);
        }
        div[data-testid="stMetric"] label {
            font-weight: 650;
            color: #475569 !important;
        }
        div[data-testid="stMetricValue"] {
            color: #174E7A !important;
        }
        div[data-testid="stExpander"] {
            background: #FFFFFF;
            border: 1px solid var(--border);
            border-radius: 10px;
        }
        [data-testid="stDataFrame"], [data-testid="stDataEditor"] {
            background: #FFFFFF;
            border-radius: 10px;
        }
        table {font-size: 0.94rem !important;}

        .note-box {
            background: #EAF4FF;
            border-left: 5px solid #2583C5;
            padding: 14px 16px;
            border-radius: 8px;
            margin: 8px 0 14px 0;
            color: #17324D !important;
        }
        .note-box p, .note-box span, .note-box b,
        .note-box strong {color: #17324D !important;}

        .result-card {
            background: #FFFFFF;
            border: 1px solid #D3E0EC;
            border-radius: 12px;
            padding: 16px;
            min-height: 170px;
            box-shadow: 0 3px 12px rgba(15, 76, 117, 0.08);
            color: #1E293B !important;
        }
        .result-card p, .result-card span, .result-card b,
        .result-card strong {color: #1E293B !important;}
        .result-card h1, .result-card h2, .result-card h3,
        .result-card h4 {color: #184E77 !important;}
        .small-muted {color: #64748B !important; font-size: 0.9rem;}
        .rank-badge {
            display: inline-block;
            padding: 4px 9px;
            border-radius: 999px;
            background: #DBEAFE;
            color: #1D4ED8 !important;
            font-weight: 700;
        }

        /* Tóm tắt hồ sơ doanh nghiệp */
        .profile-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
            gap: 0.75rem;
            margin: 0.35rem 0 1rem 0;
        }
        .profile-card {
            background: #FFFFFF;
            border: 1px solid #D3E0EC;
            border-top: 4px solid #3B82F6;
            border-radius: 10px;
            padding: 0.8rem 0.95rem;
            min-height: 82px;
            box-shadow: 0 2px 8px rgba(30, 64, 175, 0.05);
        }
        .profile-label {
            color: #64748B !important;
            font-size: 0.82rem;
            font-weight: 650;
            margin-bottom: 0.28rem;
        }
        .profile-value {
            color: #17324D !important;
            font-size: 1rem;
            font-weight: 700;
            line-height: 1.35;
            overflow-wrap: anywhere;
        }

        /* Luồng quy trình */
        .process-flow {
            display: flex;
            flex-wrap: wrap;
            align-items: center;
            gap: 0.55rem;
            padding: 0.95rem 1rem;
            margin: 0.3rem 0 1.25rem 0;
            background: #F1F7FD;
            border: 1px solid #CFE0EF;
            border-radius: 10px;
        }
        .process-step {
            display: inline-flex;
            align-items: center;
            min-height: 34px;
            padding: 0.38rem 0.7rem;
            background: #FFFFFF;
            border: 1px solid #BFD3E5;
            border-radius: 8px;
            color: #174E7A !important;
            font-size: 0.94rem;
            font-weight: 650;
            line-height: 1.25;
            box-shadow: 0 1px 4px rgba(30, 64, 175, 0.05);
        }
        .process-arrow {
            color: #0284C7 !important;
            font-size: 1.05rem;
            font-weight: 800;
        }

        /* Công thức trên nền sáng */
        .formula-card {
            margin: 0.35rem 0 0.8rem 0;
            padding: 0.9rem 1rem;
            background: #FFFFFF;
            border: 1px solid #D3E0EC;
            border-left: 4px solid #3B82F6;
            border-radius: 10px;
            box-shadow: 0 2px 8px rgba(30, 64, 175, 0.05);
        }
        .formula-scroll {
            display: block;
            width: 100%;
            max-width: 100%;
            overflow: visible;
            padding: 0;
        }
        .formula-text {
            display: block;
            width: 100%;
            min-width: 0;
            white-space: normal;
            overflow-wrap: anywhere;
            word-break: normal;
            color: #153A5B !important;
            font-family: Cambria, "Times New Roman", serif;
            font-size: clamp(1.08rem, 1.65vw, 1.48rem);
            font-style: italic;
            line-height: 1.45;
        }
        .formula-description {
            color: #334155 !important;
            line-height: 1.65;
            overflow-wrap: anywhere;
            word-break: normal;
        }

        /* Nút và thành phần tương tác */
        .stButton > button, .stDownloadButton > button {
            border-radius: 8px;
            border: 1px solid #2563EB;
            background: #2563EB;
            color: #FFFFFF !important;
        }
        .stButton > button:hover, .stDownloadButton > button:hover {
            background: #1D4ED8;
            border-color: #1D4ED8;
        }

        /* Ghi đè cuối cùng cho theme sáng: tránh chữ nhạt do CSS cũ hoặc cache */
        .stApp .process-flow {
            background: #F1F7FD !important;
            border-color: #CFE0EF !important;
        }
        .stApp .process-step {
            background: #FFFFFF !important;
            color: #174E7A !important;
            border-color: #BFD3E5 !important;
        }
        .stApp .process-arrow {
            color: #0284C7 !important;
        }
        .stApp .formula-card {
            background: #F8FAFC !important;
            border-color: #CBD5E1 !important;
            border-left-color: #2563EB !important;
        }
        .stApp .formula-card .formula-text {
            color: #0F172A !important;
        }
        .stApp p.formula-description,
        .stApp .formula-description {
            color: #334155 !important;
            opacity: 1 !important;
        }
        .stApp p.formula-description * {
            color: #334155 !important;
            opacity: 1 !important;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# Giao diện biểu đồ sáng và đồng nhất trên toàn dashboard
_LIGHT_TEMPLATE = go.layout.Template(pio.templates["plotly_white"])
_LIGHT_TEMPLATE.layout.update(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="#FFFFFF",
    font=dict(color="#1E293B", family="Arial, sans-serif", size=13),
    colorway=["#2563EB", "#0EA5E9", "#14B8A6", "#F59E0B", "#EF4444", "#8B5CF6", "#10B981", "#64748B"],
    margin=dict(l=10, r=10, t=20, b=10),
    legend=dict(
        bgcolor="rgba(255,255,255,0.92)",
        bordercolor="#CBD5E1",
        borderwidth=1,
        font=dict(color="#1E293B", size=13),
        title=dict(font=dict(color="#334155", size=13)),
    ),
   xaxis=dict(
    gridcolor="#E2E8F0",
    linecolor="#CBD5E1",
    zerolinecolor="#CBD5E1",
    tickfont=dict(color="#334155", size=12),
    title=dict(font=dict(color="#1E293B", size=13)),
),
yaxis=dict(
    gridcolor="#E2E8F0",
    linecolor="#CBD5E1",
    zerolinecolor="#CBD5E1",
    tickfont=dict(color="#334155", size=12),
    title=dict(font=dict(color="#1E293B", size=13)),
    ),
)
pio.templates["business_light"] = _LIGHT_TEMPLATE
pio.templates.default = "business_light"


BASE_DIR = Path(__file__).resolve().parent
DATA_FILES = {
    "worker": "domain_worker_desires.csv",
    "expert": "expert_rated_technological_capability.csv",
    "task": "task_statement_with_metadata.csv",
    "metadata": "domain_worker_metadata.csv",
}

FEATURE_LABELS = {
    "Automation Capacity Rating": "Năng lực tự động hóa",
    "Automation Desire Rating": "Mong muốn tự động hóa",
    "Human Agency Scale Rating": "Mức độ cần con người",
    "Interpersonal Communication Requirement": "Yêu cầu giao tiếp",
    "Domain Expertise Requirement": "Yêu cầu chuyên môn",
    "Involved Uncertainty": "Mức độ bất định",
}

WEIGHT_KEYS = {
    "Automation Capability": "Automation Capacity Rating",
    "Automation Desire": "Automation Desire Rating",
    "Human Agency": "Human Agency Scale Rating",
    "Communication Requirement": "Interpersonal Communication Requirement",
    "Domain Expertise Requirement": "Domain Expertise Requirement",
    "Involved Uncertainty": "Involved Uncertainty",
}

AGENT_META = {
    "Finance & Accounting Agent": {
        "vi": "Tài chính và Kế toán",
        "complexity": 62,
        "description": "Hỗ trợ lập ngân sách, báo cáo tài chính, kiểm soát chi phí và xử lý nghiệp vụ kế toán.",
    },
    "Risk & Compliance Agent": {
        "vi": "Rủi ro và Tuân thủ",
        "complexity": 74,
        "description": "Theo dõi quy định, phát hiện rủi ro, hỗ trợ kiểm soát nội bộ và chuẩn bị hồ sơ tuân thủ.",
    },
    "HR & Talent Agent": {
        "vi": "Nhân sự và Phát triển tài năng",
        "complexity": 55,
        "description": "Hỗ trợ tuyển dụng, đào tạo, đánh giá năng lực và quản trị thông tin nhân sự.",
    },
    "Sales & Customer Intelligence Agent": {
        "vi": "Kinh doanh và Khách hàng",
        "complexity": 58,
        "description": "Phân tích khách hàng, hỗ trợ bán hàng, định giá, truyền thông và dự báo nhu cầu.",
    },
    "Operations & Supply Chain Agent": {
        "vi": "Vận hành và Chuỗi cung ứng",
        "complexity": 68,
        "description": "Hỗ trợ mua hàng, logistics, tồn kho, lập lịch và tối ưu quy trình vận hành.",
    },
    "Strategy & Management Copilot": {
        "vi": "Chiến lược và Quản trị",
        "complexity": 70,
        "description": "Tổng hợp thông tin, phân tích phương án và hỗ trợ nhà quản trị ra quyết định.",
    },
    "Data & Reporting Agent": {
        "vi": "Dữ liệu và Báo cáo",
        "complexity": 50,
        "description": "Tự động hóa tổng hợp dữ liệu, lập báo cáo, dự báo và theo dõi chỉ số quản trị.",
    },
    "Administrative Workflow Agent": {
        "vi": "Quy trình Hành chính",
        "complexity": 38,
        "description": "Xử lý tài liệu, lịch làm việc, biểu mẫu, thư từ và các tác vụ hành chính lặp lại.",
    },
}

AGENT_KEYWORDS = {
    "Finance & Accounting Agent": [
        "financial", "finance", "account", "accounting", "budget", "cost", "tax", "invoice",
        "payment", "payroll", "treasury", "cash flow", "audit financial", "revenue", "expense",
    ],
    "Risk & Compliance Agent": [
        "compliance", "regulation", "regulatory", "risk", "legal", "fraud", "policy", "control",
        "audit", "standard", "safety", "governance", "investigate", "violation", "ethic",
    ],
    "HR & Talent Agent": [
        "employee", "personnel", "human resources", "recruit", "candidate", "training", "performance",
        "compensation", "benefit", "labor", "workforce", "staff", "talent", "career",
    ],
    "Sales & Customer Intelligence Agent": [
        "customer", "client", "sales", "market", "marketing", "advertising", "promotion", "pricing",
        "consumer", "campaign", "brand", "demand", "fundraising", "donor", "public relation",
    ],
    "Operations & Supply Chain Agent": [
        "supply", "inventory", "logistics", "procurement", "purchase", "vendor", "supplier", "production",
        "operation", "shipment", "warehouse", "schedule", "quality control", "facility", "delivery",
    ],
    "Strategy & Management Copilot": [
        "strategy", "strategic", "management", "business plan", "objective", "goal", "executive", "decision",
        "organizational", "leadership", "performance indicator", "coordinate department", "plan business",
    ],
    "Data & Reporting Agent": [
        "analyze", "analysis", "data", "report", "forecast", "metric", "statistics", "trend", "database",
        "record", "information", "research", "evaluate", "estimate", "model", "survey",
    ],
    "Administrative Workflow Agent": [
        "document", "form", "schedule meeting", "correspondence", "prepare materials", "maintain files",
        "office", "calendar", "minutes", "clerical", "arrange", "process application", "update records",
    ],
}

GOAL_AGENT_FIT = {
    "Tối ưu chi phí vận hành": {"Administrative Workflow Agent", "Operations & Supply Chain Agent", "Finance & Accounting Agent"},
    "Nâng cao năng suất": {"Data & Reporting Agent", "Administrative Workflow Agent", "Strategy & Management Copilot"},
    "Tăng cường quản trị rủi ro": {"Risk & Compliance Agent", "Finance & Accounting Agent", "Strategy & Management Copilot"},
    "Cải thiện trải nghiệm khách hàng": {"Sales & Customer Intelligence Agent", "Data & Reporting Agent"},
    "Ra quyết định dựa trên dữ liệu": {"Data & Reporting Agent", "Strategy & Management Copilot", "Finance & Accounting Agent"},
}


# =========================================================
# 2. DỮ LIỆU VÀ ÁNH XẠ AI AGENT
# =========================================================
def _require_files() -> None:
    missing = [name for name in DATA_FILES.values() if not (BASE_DIR / name).exists()]
    if missing:
        st.error("Không tìm thấy các tệp dữ liệu: " + ", ".join(missing))
        st.stop()


def map_business_agent(task: str, occupation: str) -> str:
    text = f"{task} {occupation}".lower()
    scores = {
        agent: sum(2 if " " in keyword and keyword in text else 1 for keyword in keywords if keyword in text)
        for agent, keywords in AGENT_KEYWORDS.items()
    }
    best_agent = max(scores, key=scores.get)
    if scores[best_agent] > 0:
        return best_agent

    occ = occupation.lower()
    if any(k in occ for k in ["financial", "account", "tax", "treasurer"]):
        return "Finance & Accounting Agent"
    if any(k in occ for k in ["compliance", "regulatory", "examiner"]):
        return "Risk & Compliance Agent"
    if any(k in occ for k in ["human resources", "training", "labor"]):
        return "HR & Talent Agent"
    if any(k in occ for k in ["purchasing", "logistics", "supply chain", "production"]):
        return "Operations & Supply Chain Agent"
    if any(k in occ for k in ["advertising", "fundraiser", "market"]):
        return "Sales & Customer Intelligence Agent"
    if "manager" in occ or "management" in occ:
        return "Strategy & Management Copilot"
    return "Data & Reporting Agent"


@st.cache_data(show_spinner=False)
def load_workbank() -> Tuple[pd.DataFrame, int, int, int]:
    _require_files()
    desire = pd.read_csv(BASE_DIR / DATA_FILES["worker"])
    expert = pd.read_csv(BASE_DIR / DATA_FILES["expert"])
    tasks = pd.read_csv(BASE_DIR / DATA_FILES["task"])
    metadata = pd.read_csv(BASE_DIR / DATA_FILES["metadata"])

    expert_cols = [
        "Automation Capacity Rating",
        "Physical Action Requirement",
        "Involved Uncertainty",
        "Domain Expertise Requirement",
        "Interpersonal Communication Requirement",
        "Human Agency Scale Rating",
    ]
    expert_agg = expert.groupby("Task ID", as_index=False)[expert_cols].mean()
    desire_agg = desire.groupby("Task ID", as_index=False)["Automation Desire Rating"].mean()

    merged = tasks.merge(expert_agg, on="Task ID", how="inner").merge(desire_agg, on="Task ID", how="inner")
    merged["O*NET-SOC Code"] = merged["O*NET-SOC Code"].astype(str)

    # Chủ đề 1 sử dụng hai nhóm nghề chính thức: Management (11) và Business & Financial Operations (13).
    business = merged[merged["O*NET-SOC Code"].str.startswith(("11-", "13-"), na=False)].copy()
    business["Occupation"] = business["Occupation (O*NET-SOC Title)"]
    business["Business_Domain"] = np.where(
        business["O*NET-SOC Code"].str.startswith("11-"),
        "Quản trị tổ chức",
        "Kinh doanh và tài chính",
    )
    business["AI_Agent_Category"] = business.apply(
        lambda row: map_business_agent(row["Task"], row["Occupation"]), axis=1
    )
    business["Agent_VI"] = business["AI_Agent_Category"].map(lambda x: AGENT_META[x]["vi"])
    business["Implementation_Complexity"] = business["AI_Agent_Category"].map(
        lambda x: AGENT_META[x]["complexity"]
    )

    return (
        business.reset_index(drop=True),
        metadata["User ID"].nunique(),
        expert["User ID"].nunique(),
        merged["Task ID"].nunique(),
    )


# =========================================================
# 3. HỆ THỐNG TÍNH ĐIỂM
# =========================================================
def generate_dynamic_weights(goal: str, strategy: str, compliance: int) -> Dict[str, float]:
    weights = {
        "Automation Capability": 0.23,
        "Automation Desire": 0.17,
        "Human Agency": 0.15,
        "Communication Requirement": 0.12,
        "Domain Expertise Requirement": 0.16,
        "Involved Uncertainty": 0.17,
    }

    goal_adjustments = {
        "Tối ưu chi phí vận hành": {
            "Automation Capability": 0.08,
            "Automation Desire": 0.04,
            "Involved Uncertainty": -0.03,
        },
        "Nâng cao năng suất": {
            "Automation Capability": 0.05,
            "Automation Desire": 0.08,
            "Human Agency": -0.02,
        },
        "Tăng cường quản trị rủi ro": {
            "Human Agency": 0.06,
            "Domain Expertise Requirement": 0.04,
            "Involved Uncertainty": 0.06,
        },
        "Cải thiện trải nghiệm khách hàng": {
            "Automation Desire": 0.04,
            "Communication Requirement": 0.06,
            "Human Agency": 0.03,
        },
        "Ra quyết định dựa trên dữ liệu": {
            "Automation Capability": 0.05,
            "Domain Expertise Requirement": 0.03,
            "Involved Uncertainty": 0.02,
        },
    }
    for key, delta in goal_adjustments.get(goal, {}).items():
        weights[key] += delta

    if strategy == "Tăng tốc":
        weights["Automation Capability"] += 0.07
        weights["Human Agency"] -= 0.04
        weights["Involved Uncertainty"] -= 0.02
    elif strategy == "Thận trọng":
        weights["Automation Capability"] -= 0.04
        weights["Human Agency"] += 0.05
        weights["Domain Expertise Requirement"] += 0.03
        weights["Involved Uncertainty"] += 0.05

    compliance_delta = ((compliance - 50) / 50) * 0.035
    weights["Human Agency"] += compliance_delta
    weights["Domain Expertise Requirement"] += compliance_delta
    weights["Involved Uncertainty"] += compliance_delta

    weights = {key: max(0.03, value) for key, value in weights.items()}
    total = sum(weights.values())
    return {key: value / total for key, value in weights.items()}


def confidence_factor(task_count: int) -> Tuple[float, str]:
    if task_count >= 30:
        return 1.00, "100%"
    if task_count >= 20:
        return 0.98, "98%"
    if task_count >= 10:
        return 0.96, "96%"
    if task_count >= 5:
        return 0.94, "94%"
    return 0.92, "92%"


def size_fit_modifier(agent: str, company_size: str) -> float:
    if company_size == "Doanh nghiệp nhỏ":
        return 2.5 if agent in {"Administrative Workflow Agent", "Sales & Customer Intelligence Agent", "Data & Reporting Agent"} else 0.0
    if company_size == "Doanh nghiệp lớn":
        return 2.5 if agent in {"Risk & Compliance Agent", "Finance & Accounting Agent", "Operations & Supply Chain Agent"} else 0.0
    return 1.0


def score_dataset(
    source_df: pd.DataFrame,
    weights: Dict[str, float],
    goal: str,
    company_size: str,
    budget: int,
    data_readiness: int,
    integration_readiness: int,
    compliance: int,
) -> pd.DataFrame:
    result = source_df.copy()

    normalized = {column: result[column].clip(1, 5).div(5).mul(100) for column in FEATURE_LABELS}
    positive = (
        normalized["Automation Capacity Rating"] * weights["Automation Capability"]
        + normalized["Automation Desire Rating"] * weights["Automation Desire"]
    )
    risk = (
        normalized["Human Agency Scale Rating"] * weights["Human Agency"]
        + normalized["Interpersonal Communication Requirement"] * weights["Communication Requirement"]
        + normalized["Domain Expertise Requirement"] * weights["Domain Expertise Requirement"]
        + normalized["Involved Uncertainty"] * weights["Involved Uncertainty"]
    )

    result["Reward"] = result["AI_Agent_Category"].apply(
        lambda agent: 5.0 if agent in GOAL_AGENT_FIT.get(goal, set()) else 0.0
    )
    result["Reward"] += result["AI_Agent_Category"].apply(lambda agent: size_fit_modifier(agent, company_size))
    result["Reward"] += (data_readiness - 50) * 0.06 + (integration_readiness - 50) * 0.05

    result["Penalty"] = np.maximum(0, result["Implementation_Complexity"] - budget) * 0.14
    compliance_risk = (
        normalized["Involved Uncertainty"] + normalized["Human Agency Scale Rating"]
    ) / 2
    result["Penalty"] += (compliance / 100) * compliance_risk * 0.08

    result["Decision_Score"] = (50 + positive - 0.55 * risk + result["Reward"] - result["Penalty"]).clip(0, 100).round(1)

    counts = result["AI_Agent_Category"].value_counts().to_dict()
    result["Confidence_Factor"] = result["AI_Agent_Category"].map(lambda agent: confidence_factor(counts.get(agent, 0))[0])
    result["Confidence_Label"] = result["AI_Agent_Category"].map(lambda agent: confidence_factor(counts.get(agent, 0))[1])
    result["Final_Decision_Score"] = (result["Decision_Score"] * result["Confidence_Factor"]).clip(0, 100).round(1)

    # Chỉ số ROI ước lượng tương đối, dùng để so sánh các phương án trong cùng mô hình.
    result["Estimated_ROI"] = (
        result["Final_Decision_Score"] * 0.72
        + budget * 0.10
        + data_readiness * 0.08
        + integration_readiness * 0.06
        + (100 - result["Implementation_Complexity"]) * 0.04
        - (compliance / 100) * normalized["Involved Uncertainty"] * 0.05
    ).clip(0, 100).round(1)
    return result


def deployment_model(score: float) -> str:
    if score >= 78:
        return "Tự động hóa có kiểm soát"
    if score >= 62:
        return "AI Copilot"
    if score >= 48:
        return "Human-in-the-loop"
    return "Duy trì xử lý bởi con người"


def investment_recommendation(score: float, roi: float) -> str:
    if score >= 70 and roi >= 70:
        return "Ưu tiên đầu tư"
    if score >= 60 and roi >= 60:
        return "Triển khai thí điểm"
    if score >= 48:
        return "Theo dõi và chuẩn bị"
    return "Chưa ưu tiên"


def build_agent_ranking(scored_df: pd.DataFrame) -> pd.DataFrame:
    ranking = scored_df.groupby(["AI_Agent_Category", "Agent_VI"], as_index=False).agg(
        So_tac_vu=("Task ID", "nunique"),
        So_nghe=("Occupation", "nunique"),
        Decision_Score=("Final_Decision_Score", "mean"),
        Estimated_ROI=("Estimated_ROI", "mean"),
        Automation_Capability=("Automation Capacity Rating", "mean"),
        Automation_Desire=("Automation Desire Rating", "mean"),
        Human_Agency=("Human Agency Scale Rating", "mean"),
        Uncertainty=("Involved Uncertainty", "mean"),
        Implementation_Complexity=("Implementation_Complexity", "mean"),
    )
    ranking["Confidence"] = ranking["So_tac_vu"].apply(lambda n: confidence_factor(int(n))[1])
    ranking["Mo_hinh_trien_khai"] = ranking["Decision_Score"].apply(deployment_model)
    ranking["Khuyen_nghi"] = ranking.apply(
        lambda row: investment_recommendation(row["Decision_Score"], row["Estimated_ROI"]), axis=1
    )
    return ranking.sort_values(["Estimated_ROI", "Decision_Score"], ascending=False).reset_index(drop=True)


# =========================================================
# 4. HỒ SƠ DOANH NGHIỆP
# =========================================================
raw_df, worker_count, expert_count, total_workbank_tasks = load_workbank()

st.sidebar.markdown("## HỒ SƠ DOANH NGHIỆP")
profile_mode = st.sidebar.selectbox("Phương thức thiết lập", ["Cấu hình mẫu", "Tùy chỉnh"])

if profile_mode == "Cấu hình mẫu":
    preset = st.sidebar.selectbox(
        "Kịch bản doanh nghiệp",
        ["SME tối ưu vận hành", "Doanh nghiệp tài chính kiểm soát rủi ro", "Tập đoàn chuyển đổi số"],
    )
    presets = {
        "SME tối ưu vận hành": {
            "goal": "Tối ưu chi phí vận hành",
            "strategy": "Cân bằng",
            "size": "Doanh nghiệp vừa",
            "budget": 55,
            "data": 55,
            "integration": 50,
            "compliance": 45,
        },
        "Doanh nghiệp tài chính kiểm soát rủi ro": {
            "goal": "Tăng cường quản trị rủi ro",
            "strategy": "Thận trọng",
            "size": "Doanh nghiệp lớn",
            "budget": 75,
            "data": 75,
            "integration": 65,
            "compliance": 90,
        },
        "Tập đoàn chuyển đổi số": {
            "goal": "Ra quyết định dựa trên dữ liệu",
            "strategy": "Tăng tốc",
            "size": "Doanh nghiệp lớn",
            "budget": 85,
            "data": 80,
            "integration": 80,
            "compliance": 70,
        },
    }
    cfg = presets[preset]
    profile_name = preset
    goal = cfg["goal"]
    strategy = cfg["strategy"]
    company_size = cfg["size"]
    budget = cfg["budget"]
    data_readiness = cfg["data"]
    integration_readiness = cfg["integration"]
    compliance = cfg["compliance"]
else:
    profile_name = "Cấu hình tùy chỉnh"
    goal = st.sidebar.selectbox("Mục tiêu chiến lược", list(GOAL_AGENT_FIT.keys()))
    strategy = st.sidebar.selectbox("Chiến lược triển khai", ["Thận trọng", "Cân bằng", "Tăng tốc"], index=1)
    company_size = st.sidebar.selectbox("Quy mô doanh nghiệp", ["Doanh nghiệp nhỏ", "Doanh nghiệp vừa", "Doanh nghiệp lớn"], index=1)
    budget = st.sidebar.slider("Mức ngân sách", 0, 100, 55)
    data_readiness = st.sidebar.slider("Mức sẵn sàng dữ liệu", 0, 100, 60)
    integration_readiness = st.sidebar.slider("Khả năng tích hợp hệ thống", 0, 100, 55)
    compliance = st.sidebar.slider("Mức ưu tiên tuân thủ", 0, 100, 65)

st.sidebar.caption("Các tiêu chí được chuẩn hóa trên thang 0–100 và dùng để điều chỉnh trọng số, phần thưởng và mức phạt của mô hình.")

weights = generate_dynamic_weights(goal, strategy, compliance)
scored_df = score_dataset(
    raw_df,
    weights,
    goal,
    company_size,
    budget,
    data_readiness,
    integration_readiness,
    compliance,
)
ranking_df = build_agent_ranking(scored_df)

st.sidebar.markdown("---")
page = st.sidebar.radio(
    "ĐIỀU HƯỚNG",
    [
        "1. Tổng quan dữ liệu",
        "2. Cấu hình và phương pháp",
        "3. Phân tích trực quan",
        "4. Xếp hạng AI Agent",
        "5. Khuyến nghị đầu tư",
    ],
)


# =========================================================
# 5. CÁC TRANG DASHBOARD
# =========================================================
def page_overview() -> None:
    st.title("HỆ THỐNG HỖ TRỢ LỰA CHỌN AI AGENT CHO DOANH NGHIỆP")
    st.markdown(
        "Dashboard phân tích và khuyến nghị ứng dụng AI Agent trong nhóm ngành **Kinh doanh, tài chính và quản trị tổ chức**, sử dụng dữ liệu WORKBank kết hợp với hồ sơ doanh nghiệp."
    )

    c1, c2, c3, c4, c5 = st.columns(5)
    c1.metric("Tác vụ phân tích", f"{scored_df['Task ID'].nunique():,}")
    c2.metric("Nghề nghiệp", f"{scored_df['Occupation'].nunique():,}")
    c3.metric("Nhóm AI Agent", f"{scored_df['AI_Agent_Category'].nunique():,}")
    c4.metric("Người lao động khảo sát", f"{worker_count:,}")
    c5.metric("Chuyên gia đánh giá", f"{expert_count:,}")

    st.markdown(
        f"""
        <div class="note-box">
            Phạm vi chủ đề được xác định theo mã nghề O*NET-SOC: <b>11 - Management Occupations</b> và
            <b>13 - Business and Financial Operations Occupations</b>. Toàn bộ WORKBank có {total_workbank_tasks:,} tác vụ;
            dashboard tập trung vào {scored_df['Task ID'].nunique():,} tác vụ phù hợp với chủ đề 1.
        </div>
        """,
        unsafe_allow_html=True,
    )

    left, right = st.columns([1.1, 1])
    with left:
        st.subheader("Phân bố tác vụ theo nhóm AI Agent")
        counts = scored_df.groupby(["Agent_VI", "AI_Agent_Category"], as_index=False).agg(So_tac_vu=("Task ID", "nunique"))
        fig = px.bar(
            counts.sort_values("So_tac_vu"),
            x="So_tac_vu",
            y="Agent_VI",
            orientation="h",
            text="So_tac_vu",
            labels={"So_tac_vu": "Số tác vụ", "Agent_VI": "Nhóm AI Agent"},
        )
        fig.update_layout(height=430, showlegend=False, margin=dict(l=10, r=10, t=10, b=10))
        st.plotly_chart(fig, use_container_width=True)

    with right:
        st.subheader("Cơ cấu lĩnh vực nghề nghiệp")
        domain_counts = scored_df.groupby("Business_Domain", as_index=False).agg(So_tac_vu=("Task ID", "nunique"))
        fig = px.pie(domain_counts, values="So_tac_vu", names="Business_Domain", hole=0.46)
        fig.update_traces(textinfo="percent+label")
        fig.update_layout(height=430, margin=dict(l=10, r=10, t=10, b=10), showlegend=False)
        st.plotly_chart(fig, use_container_width=True)

    st.subheader("Các nghề có nhiều tác vụ được đánh giá")
    top_occ = scored_df.groupby("Occupation", as_index=False).agg(So_tac_vu=("Task ID", "nunique")).nlargest(10, "So_tac_vu")
    fig = px.bar(top_occ.sort_values("So_tac_vu"), x="So_tac_vu", y="Occupation", orientation="h", text="So_tac_vu")
    fig.update_layout(height=430, yaxis_title="Nghề nghiệp", xaxis_title="Số tác vụ", margin=dict(l=10, r=10, t=10, b=10))
    st.plotly_chart(fig, use_container_width=True)

    with st.expander("Phương pháp ánh xạ tác vụ sang AI Agent"):
        st.markdown(
            "Các tác vụ được ánh xạ vào tám nhóm AI Agent bằng bộ từ khóa chức năng do nhóm xây dựng. Đây là lớp phân loại phục vụ phân tích và không phải nhãn gốc của WORKBank. Khi nhiều nhóm cùng phù hợp, hệ thống chọn nhóm có số từ khóa trùng khớp cao nhất và sử dụng nghề nghiệp làm quy tắc dự phòng."
        )


def page_method() -> None:
    st.title("CẤU HÌNH DOANH NGHIỆP VÀ PHƯƠNG PHÁP TÍNH")
    st.markdown(
        "Hồ sơ doanh nghiệp là đầu vào điều chỉnh trọng số, phần thưởng và mức phạt trước khi hệ thống xếp hạng các nhóm AI Agent."
    )

    st.subheader("Hồ sơ doanh nghiệp đang áp dụng")
    st.markdown(
        f"""
        <div class="profile-grid">
            <div class="profile-card">
                <div class="profile-label">Kịch bản</div>
                <div class="profile-value">{profile_name}</div>
            </div>
            <div class="profile-card">
                <div class="profile-label">Mục tiêu chiến lược</div>
                <div class="profile-value">{goal}</div>
            </div>
            <div class="profile-card">
                <div class="profile-label">Chiến lược triển khai</div>
                <div class="profile-value">{strategy}</div>
            </div>
            <div class="profile-card">
                <div class="profile-label">Quy mô doanh nghiệp</div>
                <div class="profile-value">{company_size}</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Ngân sách", f"{budget}/100")
    m2.metric("Sẵn sàng dữ liệu", f"{data_readiness}/100")
    m3.metric("Khả năng tích hợp", f"{integration_readiness}/100")
    m4.metric("Ưu tiên tuân thủ", f"{compliance}/100")

    st.caption(
        "Các giá trị đầu vào được chuẩn hóa trên thang 0–100 và được sử dụng xuyên suốt trong mô hình tính điểm."
    )

    with st.expander("Xem đầy đủ cấu hình đầu vào"):
        profile_table = pd.DataFrame(
            {
                "Tiêu chí": [
                    "Kịch bản",
                    "Mục tiêu chiến lược",
                    "Chiến lược triển khai",
                    "Quy mô doanh nghiệp",
                    "Mức ngân sách",
                    "Sẵn sàng dữ liệu",
                    "Khả năng tích hợp",
                    "Ưu tiên tuân thủ",
                ],
                "Giá trị": [
                    profile_name,
                    goal,
                    strategy,
                    company_size,
                    f"{budget}/100",
                    f"{data_readiness}/100",
                    f"{integration_readiness}/100",
                    f"{compliance}/100",
                ],
            }
        )
        st.dataframe(profile_table, hide_index=True, use_container_width=True)

    st.subheader("Trọng số động")
    weight_df = pd.DataFrame(
        {
            "Đặc trưng": [FEATURE_LABELS.get(WEIGHT_KEYS[key], key) for key in weights.keys()],
            "Trọng số": [value * 100 for value in weights.values()],
        }
    ).sort_values("Trọng số")
    fig = px.bar(
        weight_df,
        x="Trọng số",
        y="Đặc trưng",
        orientation="h",
        text=weight_df["Trọng số"].map(lambda x: f"{x:.1f}%"),
    )
    fig.update_layout(
        height=400,
        xaxis_title="Trọng số (%)",
        yaxis_title="",
        margin=dict(l=10, r=10, t=10, b=10),
    )
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Quy trình ra quyết định")
    st.markdown(
        """
        <div class="process-flow" style="background:#F1F7FD!important;border:1px solid #CFE0EF!important;">
            <span class="process-step" style="background:#FFFFFF!important;color:#174E7A!important;border-color:#BFD3E5!important;">Hồ sơ doanh nghiệp</span><span class="process-arrow" style="color:#0284C7!important;">→</span>
            <span class="process-step" style="background:#FFFFFF!important;color:#174E7A!important;border-color:#BFD3E5!important;">Dynamic Weight</span><span class="process-arrow" style="color:#0284C7!important;">→</span>
            <span class="process-step" style="background:#FFFFFF!important;color:#174E7A!important;border-color:#BFD3E5!important;">Decision Score</span><span class="process-arrow" style="color:#0284C7!important;">→</span>
            <span class="process-step" style="background:#FFFFFF!important;color:#174E7A!important;border-color:#BFD3E5!important;">Confidence Factor</span><span class="process-arrow" style="color:#0284C7!important;">→</span>
            <span class="process-step" style="background:#FFFFFF!important;color:#174E7A!important;border-color:#BFD3E5!important;">Final Decision Score</span><span class="process-arrow" style="color:#0284C7!important;">→</span>
            <span class="process-step" style="background:#FFFFFF!important;color:#174E7A!important;border-color:#BFD3E5!important;">Estimated ROI</span><span class="process-arrow" style="color:#0284C7!important;">→</span>
            <span class="process-step" style="background:#FFFFFF!important;color:#174E7A!important;border-color:#BFD3E5!important;">Xếp hạng và khuyến nghị</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("#### Decision Score")
    st.markdown(
        """
        <div class="formula-card" style="background:#F8FAFC!important;border:1px solid #CBD5E1!important;border-left:4px solid #2563EB!important;">
            <div class="formula-scroll">
                <span class="formula-text" style="color:#0F172A!important;">Decision Score = Base Score + Reward − Penalty</span>
            </div>
        </div>
        <div class="formula-card" style="background:#F8FAFC!important;border:1px solid #CBD5E1!important;border-left:4px solid #2563EB!important;">
            <div class="formula-scroll">
                <span class="formula-text" style="color:#0F172A!important;">Final Decision Score = Decision Score × Confidence Factor</span>
            </div>
        </div>
        <p class="formula-description" style="color:#334155!important;opacity:1!important;">
            Decision Score kết hợp năng lực và mong muốn tự động hóa với các yêu cầu về con người, giao tiếp, chuyên môn và mức độ bất định. Reward phản ánh độ phù hợp với mục tiêu và quy mô doanh nghiệp; Penalty phản ánh chênh lệch ngân sách, độ phức tạp và yêu cầu tuân thủ.
        </p>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("#### Estimated ROI")
    st.markdown(
        """
        <div class="formula-card" style="background:#F8FAFC!important;border:1px solid #CBD5E1!important;border-left:4px solid #2563EB!important;">
            <div class="formula-scroll">
                <span class="formula-text" style="color:#0F172A!important;">Estimated ROI = 0.72F + 0.10B + 0.08D + 0.06I + 0.04(100 − C) − R</span>
            </div>
        </div>
        <p class="formula-description" style="color:#334155!important;opacity:1!important;">
            Trong đó: F là Final Decision Score; B là ngân sách; D là mức sẵn sàng dữ liệu; I là khả năng tích hợp; C là độ phức tạp triển khai; R là điều chỉnh rủi ro tuân thủ.
        </p>
        """,
        unsafe_allow_html=True,
    )

    st.info(
        "Estimated ROI là chỉ số ước lượng tương đối trên thang 0–100, dùng để so sánh các phương án trong cùng mô hình. Chỉ số này không thay thế phép tính tỷ suất hoàn vốn dựa trên dữ liệu doanh thu và chi phí thực tế."
    )
    st.caption(
        "Các trọng số và ngưỡng đánh giá là giả định phân tích do nhóm đề xuất; kết quả mang tính hỗ trợ ra quyết định và cần được kiểm định thêm khi có dữ liệu triển khai thực tế."
    )

    st.subheader("Bảng Confidence Factor")
    confidence_table = pd.DataFrame(
        {
            "Số tác vụ thuộc AI Agent": ["≥ 30", "20–29", "10–19", "5–9", "< 5"],
            "Confidence Factor": ["1.00", "0.98", "0.96", "0.94", "0.92"],
            "Ý nghĩa": [
                "Mức ổn định cao",
                "Mức ổn định tốt",
                "Mức ổn định khá",
                "Cần diễn giải thận trọng",
                "Mẫu nhỏ, chỉ dùng tham khảo",
            ],
        }
    )
    st.dataframe(confidence_table, hide_index=True, use_container_width=True)


def page_visual_analysis() -> None:
    st.title("TRỰC QUAN CƠ CHẾ RA QUYẾT ĐỊNH")
    st.markdown(
        "Trang này minh họa cách dữ liệu WORKBank và hồ sơ doanh nghiệp được chuyển thành "
        "Decision Score, Estimated ROI và kết quả xếp hạng AI Agent."
    )

    selected_agents = st.multiselect(
        "Lọc nhóm AI Agent",
        options=ranking_df["Agent_VI"].tolist(),
        default=ranking_df["Agent_VI"].tolist(),
    )
    filtered = scored_df[scored_df["Agent_VI"].isin(selected_agents)].copy()
    if filtered.empty:
        st.warning("Vui lòng chọn ít nhất một nhóm AI Agent.")
        return

    st.subheader("Quy trình hệ thống vận hành")
    st.markdown(
        """
        <div class="process-flow" style="background:#F1F7FD!important;border:1px solid #CFE0EF!important;">
            <span class="process-step" style="background:#FFFFFF!important;color:#174E7A!important;border-color:#BFD3E5!important;">Dữ liệu WORKBank</span><span class="process-arrow" style="color:#0284C7!important;">→</span>
            <span class="process-step" style="background:#FFFFFF!important;color:#174E7A!important;border-color:#BFD3E5!important;">Hồ sơ doanh nghiệp</span><span class="process-arrow" style="color:#0284C7!important;">→</span>
            <span class="process-step" style="background:#FFFFFF!important;color:#174E7A!important;border-color:#BFD3E5!important;">Trọng số động</span><span class="process-arrow" style="color:#0284C7!important;">→</span>
            <span class="process-step" style="background:#FFFFFF!important;color:#174E7A!important;border-color:#BFD3E5!important;">Decision Score</span><span class="process-arrow" style="color:#0284C7!important;">→</span>
            <span class="process-step" style="background:#FFFFFF!important;color:#174E7A!important;border-color:#BFD3E5!important;">Confidence Factor</span><span class="process-arrow" style="color:#0284C7!important;">→</span>
            <span class="process-step" style="background:#FFFFFF!important;color:#174E7A!important;border-color:#BFD3E5!important;">Estimated ROI</span><span class="process-arrow" style="color:#0284C7!important;">→</span>
            <span class="process-step" style="background:#FFFFFF!important;color:#174E7A!important;border-color:#BFD3E5!important;">Xếp hạng và khuyến nghị</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.subheader("Mức đóng góp của các biến vào Decision Score")
    normalized = {
        column: filtered[column].clip(1, 5).div(5).mul(100)
        for column in FEATURE_LABELS
    }
    contribution = pd.DataFrame(
        {
            "Agent_VI": filtered["Agent_VI"],
            "Năng lực tự động hóa": normalized["Automation Capacity Rating"] * weights["Automation Capability"],
            "Mong muốn tự động hóa": normalized["Automation Desire Rating"] * weights["Automation Desire"],
            "Mức độ cần con người": -0.55 * normalized["Human Agency Scale Rating"] * weights["Human Agency"],
            "Yêu cầu giao tiếp": -0.55 * normalized["Interpersonal Communication Requirement"] * weights["Communication Requirement"],
            "Yêu cầu chuyên môn": -0.55 * normalized["Domain Expertise Requirement"] * weights["Domain Expertise Requirement"],
            "Mức độ bất định": -0.55 * normalized["Involved Uncertainty"] * weights["Involved Uncertainty"],
            "Reward": filtered["Reward"],
            "Penalty": -filtered["Penalty"],
        }
    )
    contribution_summary = contribution.groupby("Agent_VI", as_index=False).mean(numeric_only=True)
    contribution_long = contribution_summary.melt(
        id_vars="Agent_VI",
        var_name="Thành phần",
        value_name="Mức đóng góp",
    )
    agent_order = (
        ranking_df[ranking_df["Agent_VI"].isin(selected_agents)]
        .sort_values("Decision_Score")["Agent_VI"]
        .tolist()
    )
    fig = px.bar(
        contribution_long,
        x="Mức đóng góp",
        y="Agent_VI",
        color="Thành phần",
        orientation="h",
        barmode="relative",
        category_orders={"Agent_VI": agent_order},
        labels={"Agent_VI": "Nhóm AI Agent", "Mức đóng góp": "Điểm đóng góp trung bình"},
    )
    fig.add_vline(x=0, line_color="#94A3B8", line_width=1)
    fig.update_layout(
        height=560,
        yaxis_title="",
        legend_title="Thành phần",
        margin=dict(l=10, r=10, t=10, b=10),
    )
    st.plotly_chart(fig, use_container_width=True)
    st.caption(
        "Giá trị dương làm tăng Decision Score; Giá trị âm làm giảm điểm. "
        "Base Score được cố định ở mức 50 nên không thể hiện trong biểu đồ."
    )

    left, right = st.columns([1.1, 1])
    with left:
        st.subheader("Bối cảnh dữ liệu đầu vào")
        scatter_data = filtered.groupby(["AI_Agent_Category", "Agent_VI"], as_index=False).agg(
            Automation_Desire=("Automation Desire Rating", "mean"),
            Automation_Capability=("Automation Capacity Rating", "mean"),
            So_tac_vu=("Task ID", "nunique"),
            Human_Agency=("Human Agency Scale Rating", "mean"),
        )
        fig = px.scatter(
            scatter_data,
            x="Automation_Desire",
            y="Automation_Capability",
            size="So_tac_vu",
            color="Agent_VI",
            hover_name="Agent_VI",
            hover_data={"So_tac_vu": True, "Human_Agency": ":.2f", "AI_Agent_Category": False},
            labels={
                "Automation_Desire": "Mong muốn tự động hóa (1–5)",
                "Automation_Capability": "Năng lực công nghệ (1–5)",
                "Agent_VI": "Nhóm AI Agent",
            },
        )
        x_mid = scatter_data["Automation_Desire"].median()
        y_mid = scatter_data["Automation_Capability"].median()
        fig.add_vline(x=x_mid, line_dash="dash", line_color="#64748B")
        fig.add_hline(y=y_mid, line_dash="dash", line_color="#64748B")
        fig.update_layout(height=500, legend_title_text="Nhóm AI Agent", margin=dict(l=10, r=10, t=10, b=10))
        st.plotly_chart(fig, use_container_width=True)

    with right:
        st.subheader("Kết quả sau khi tính điểm")
        chart_df = ranking_df[ranking_df["Agent_VI"].isin(selected_agents)].sort_values("Estimated_ROI")
        fig = go.Figure()
        fig.add_trace(go.Bar(name="Decision Score", x=chart_df["Decision_Score"], y=chart_df["Agent_VI"], orientation="h"))
        fig.add_trace(go.Bar(name="Estimated ROI", x=chart_df["Estimated_ROI"], y=chart_df["Agent_VI"], orientation="h"))
        fig.update_layout(
            barmode="group",
            height=500,
            xaxis_title="Điểm (0–100)",
            yaxis_title="",
            margin=dict(l=10, r=10, t=10, b=10),
        )
        st.plotly_chart(fig, use_container_width=True)

    st.subheader("Khám phá tác vụ chi tiết")
    task_view = filtered[
        [
            "Occupation",
            "Task",
            "Agent_VI",
            "Automation Capacity Rating",
            "Automation Desire Rating",
            "Human Agency Scale Rating",
            "Final_Decision_Score",
            "Estimated_ROI",
        ]
    ].rename(
        columns={
            "Occupation": "Nghề nghiệp",
            "Task": "Tác vụ",
            "Agent_VI": "Nhóm AI Agent",
            "Automation Capacity Rating": "Năng lực tự động hóa",
            "Automation Desire Rating": "Mong muốn tự động hóa",
            "Human Agency Scale Rating": "Mức độ cần con người",
            "Final_Decision_Score": "Decision Score",
            "Estimated_ROI": "Estimated ROI",
        }
    )
    st.dataframe(task_view, use_container_width=True, hide_index=True, height=360)

def page_ranking() -> None:
    st.title("XẾP HẠNG DANH MỤC AI AGENT")
    st.markdown("Kết quả xếp hạng thay đổi theo hồ sơ doanh nghiệp đang được thiết lập tại thanh bên.")

    top = ranking_df.head(3)
    cols = st.columns(3)
    for idx, (_, row) in enumerate(top.iterrows()):
        with cols[idx]:
            st.markdown(
                f"""
                <div class="result-card">
                    <span class="rank-badge">Hạng {idx + 1}</span>
                    <h3>{row['Agent_VI']}</h3>
                    <p><b>Decision Score:</b> {row['Decision_Score']:.1f}/100<br>
                    <b>Estimated ROI:</b> {row['Estimated_ROI']:.1f}/100<br>
                    <b>Confidence:</b> {row['Confidence']}<br>
                    <b>Khuyến nghị:</b> {row['Khuyen_nghi']}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.subheader("Bảng xếp hạng chi tiết")
    st.markdown(
        "Bảng tổng hợp Decision Score, Estimated ROI, độ tin cậy và khuyến nghị triển khai của toàn bộ danh mục AI Agent."
    )

    display_rank = ranking_df.copy()
    display_rank.index = np.arange(1, len(display_rank) + 1)
    display_rank = display_rank.reset_index().rename(
        columns={
            "index": "Hạng",
            "Agent_VI": "Nhóm AI Agent",
            "So_tac_vu": "Số tác vụ",
            "So_nghe": "Số nghề",
            "Decision_Score": "Decision Score",
            "Estimated_ROI": "Estimated ROI",
            "Implementation_Complexity": "Độ phức tạp",
            "Mo_hinh_trien_khai": "Mô hình triển khai",
            "Khuyen_nghi": "Khuyến nghị",
        }
    )
    st.dataframe(
        display_rank[
            [
                "Hạng",
                "Nhóm AI Agent",
                "Số tác vụ",
                "Số nghề",
                "Decision Score",
                "Estimated ROI",
                "Confidence",
                "Độ phức tạp",
                "Mô hình triển khai",
                "Khuyến nghị",
            ]
        ].round(2),
        use_container_width=True,
        hide_index=True,
    )

    csv = display_rank.to_csv(index=False).encode("utf-8-sig")
    st.download_button("Tải bảng xếp hạng CSV", csv, "xep_hang_ai_agent.csv", "text/csv")

    st.subheader("Hồ sơ đa chiều của AI Agent")
    selected = st.selectbox("Chọn AI Agent", ranking_df["Agent_VI"].tolist())
    selected_key = ranking_df.loc[ranking_df["Agent_VI"] == selected, "AI_Agent_Category"].iloc[0]
    subset = scored_df[scored_df["AI_Agent_Category"] == selected_key]
    categories = list(FEATURE_LABELS.values())
    values = [subset[column].mean() for column in FEATURE_LABELS]
    fig = go.Figure(go.Scatterpolar(r=values + [values[0]], theta=categories + [categories[0]], fill="toself", name=selected))
    fig.update_layout(polar=dict(radialaxis=dict(visible=True, range=[0, 5])), height=480, margin=dict(l=30, r=30, t=30, b=30))
    st.plotly_chart(fig, use_container_width=True)
    st.caption(AGENT_META[selected_key]["description"])


def build_scenario(goal_value: str, strategy_value: str, budget_value: int, data_value: int, integration_value: int, compliance_value: int) -> pd.DataFrame:
    scenario_weights = generate_dynamic_weights(goal_value, strategy_value, compliance_value)
    scenario_scored = score_dataset(
        raw_df,
        scenario_weights,
        goal_value,
        company_size,
        budget_value,
        data_value,
        integration_value,
        compliance_value,
    )
    return build_agent_ranking(scenario_scored)


def page_recommendation() -> None:
    st.title("KHUYẾN NGHỊ ĐẦU TƯ VÀ LỘ TRÌNH TRIỂN KHAI")
    st.markdown("Trang này chuyển kết quả định lượng thành danh mục ưu tiên và định hướng triển khai theo từng giai đoạn.")

    top3 = ranking_df.head(3).copy()
    best = top3.iloc[0]
    st.success(
        f"Phương án ưu tiên: **{best['Agent_VI']}** với Decision Score {best['Decision_Score']:.1f}/100 và Estimated ROI {best['Estimated_ROI']:.1f}/100."
    )

    st.subheader("Ma trận lợi ích và độ phức tạp")
    fig = px.scatter(
        ranking_df,
        x="Implementation_Complexity",
        y="Estimated_ROI",
        size="So_tac_vu",
        color="Khuyen_nghi",
        text="Agent_VI",
        hover_name="Agent_VI",
        hover_data={"Decision_Score": ":.1f", "Confidence": True, "So_tac_vu": True},
        labels={
            "Implementation_Complexity": "Độ phức tạp triển khai",
            "Estimated_ROI": "Estimated ROI",
            "Khuyen_nghi": "Khuyến nghị",
        },
    )
    fig.add_vline(x=ranking_df["Implementation_Complexity"].median(), line_dash="dash", line_color="#64748B")
    fig.add_hline(y=ranking_df["Estimated_ROI"].median(), line_dash="dash", line_color="#64748B")
    fig.update_traces(textposition="top center")
    fig.update_layout(height=580, margin=dict(l=10, r=10, t=10, b=10))
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Danh mục ưu tiên")
    cols = st.columns(3)
    phase_names = ["Giai đoạn 1: Thí điểm", "Giai đoạn 2: Mở rộng", "Giai đoạn 3: Chuẩn hóa"]
    for idx, (_, row) in enumerate(top3.iterrows()):
        agent_key = row["AI_Agent_Category"]
        with cols[idx]:
            st.markdown(
                f"""
                <div class="result-card">
                    <h3>{phase_names[idx]}</h3>
                    <p><b>{row['Agent_VI']}</b></p>
                    <p>{AGENT_META[agent_key]['description']}</p>
                    <p><b>Mô hình:</b> {row['Mo_hinh_trien_khai']}<br>
                    <b>Confidence:</b> {row['Confidence']}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.subheader("Phân tích kịch bản")
    scenario_choice = st.radio(
        "So sánh cấu hình hiện tại với một kịch bản thay thế",
        ["Kịch bản thận trọng", "Kịch bản tăng tốc"],
        horizontal=True,
    )
    if scenario_choice == "Kịch bản thận trọng":
        alternative = build_scenario("Tăng cường quản trị rủi ro", "Thận trọng", max(35, budget - 10), data_readiness, max(35, integration_readiness - 10), min(100, compliance + 20))
    else:
        alternative = build_scenario("Nâng cao năng suất", "Tăng tốc", min(100, budget + 15), min(100, data_readiness + 15), min(100, integration_readiness + 15), max(20, compliance - 15))

    comparison = ranking_df[["Agent_VI", "Estimated_ROI"]].merge(
        alternative[["Agent_VI", "Estimated_ROI"]], on="Agent_VI", suffixes=("_Hien_tai", "_Kich_ban")
    )
    melted = comparison.melt(id_vars="Agent_VI", var_name="Kịch bản", value_name="Estimated ROI")
    melted["Kịch bản"] = melted["Kịch bản"].map(
        {"Estimated_ROI_Hien_tai": "Hiện tại", "Estimated_ROI_Kich_ban": scenario_choice}
    )
    fig = px.bar(melted, x="Estimated ROI", y="Agent_VI", color="Kịch bản", barmode="group", orientation="h")
    fig.update_layout(height=520, yaxis_title="", margin=dict(l=10, r=10, t=10, b=10))
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Nguyên tắc triển khai")
    st.markdown(
        """
        1. **Thí điểm có phạm vi:** bắt đầu từ một quy trình rõ ràng, dữ liệu sẵn có và có chỉ số đánh giá trước triển khai.  
        2. **Duy trì Human-in-the-loop:** các tác vụ có yêu cầu chuyên môn, giao tiếp hoặc bất định cao cần cơ chế phê duyệt của con người.  
        3. **Đo lường bằng dữ liệu thực tế:** cập nhật chi phí, thời gian xử lý, tỷ lệ lỗi và lợi ích tài chính để hiệu chỉnh Estimated ROI.  
        4. **Mở rộng theo kết quả:** chỉ nhân rộng khi thí điểm đạt mục tiêu về hiệu quả, chất lượng và tuân thủ.
        """
    )


if page == "1. Tổng quan dữ liệu":
    page_overview()
elif page == "2. Cấu hình và phương pháp":
    page_method()
elif page == "3. Phân tích trực quan":
    page_visual_analysis()
elif page == "4. Xếp hạng AI Agent":
    page_ranking()
else:
    page_recommendation()
