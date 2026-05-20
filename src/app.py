import streamlit as st
import pandas as pd
import time
import os

from utils.llm_config import get_llm
from utils.chroma_logger import (
    store_interaction,
    search_similar_prompts
)
from utils.logger import save_log

from agents.carbon_agent import CarbonAgent
from agents.summary_agent import SummaryAgent
from agents.optimization_agent import OptimizationAgent

AVAILABLE_MODELS = {

    "Gemma3 12B": "gemma3:12b",

    "Llama3": "llama3",

    "Mistral": "mistral"
}

st.set_page_config(
    page_title="GreenPrompt AI",
    page_icon="🌱",
    layout="wide"
)

carbon_agent = CarbonAgent()

summary_agent = SummaryAgent()

optimization_agent = OptimizationAgent()

st.title("🌱 GreenPrompt AI")

st.subheader(
    "Enterprise AI Sustainability & Carbon Observability Platform"
)

st.markdown("---")

# SIDEBAR

st.sidebar.header("⚙️ Configuration")

region = st.sidebar.selectbox(
    "Select Datacenter Region",
    ["India", "US", "EU", "Nordics"]
)

selected_model_name = st.sidebar.selectbox(
    "🤖 Select AI Model",
    list(AVAILABLE_MODELS.keys())
)

recommended_model = AVAILABLE_MODELS[
    selected_model_name
]

st.sidebar.markdown("---")

st.sidebar.info(
    """
    GreenPrompt AI helps enterprises:

    • Track AI carbon emissions

    • Monitor GPU energy usage

    • Analyze production AI logs

    • Optimize model efficiency

    • Reduce enterprise AI footprint
    """
)

# MAIN UI

st.header("💬 AI Prompt Analysis")

user_prompt = st.text_area(
    "Enter your prompt",
    placeholder="Ask anything...",
    height=150
)

if st.button("🚀 Generate Response"):

    if user_prompt.strip():

        st.info(
            f"🤖 Selected Model: {selected_model_name}"
        )

        # RAG SEARCH

        similar_logs = search_similar_prompts(
            user_prompt
        )

        if similar_logs:

            st.subheader(
                "🧠 Similar Previous Queries"
            )

            for item in similar_logs:

                st.write(
                    f"• {item}"
                )

        # LOAD LLM

        llm = get_llm(recommended_model)

        with st.spinner(
            "Generating AI response..."
        ):

            start_time = time.time()

            response = llm.invoke(user_prompt)

            end_time = time.time()

        output = response.content

        latency = round(
            end_time - start_time,
            2
        )

        st.subheader("🤖 AI Response")

        st.success(output)

        # TOKEN ESTIMATION

        input_tokens = max(
            1,
            int(len(user_prompt) / 4)
        )

        output_tokens = max(
            1,
            int(len(output) / 4)
        )

        total_tokens = (
            input_tokens
            + output_tokens
        )

        # CARBON ANALYSIS

        carbon_result = carbon_agent.analyze(
            recommended_model,
            total_tokens,
            region
        )

        st.subheader(
            "🌍 Sustainability Metrics"
        )

        col1, col2, col3 = st.columns(3)

        with col1:

            st.metric(
                "Carbon Emission",
                f"{carbon_result['carbon']} gCO2e"
            )

        with col2:

            st.metric(
                "GPU Power",
                f"{carbon_result['gpu_power']} W"
            )

        with col3:

            st.metric(
                "Grid Intensity",
                f"{carbon_result['carbon_intensity']} gCO2/kWh"
            )

        st.metric(
            "Emission Level",
            carbon_result["level"]
        )

        st.metric(
            "Latency",
            f"{latency}s"
        )

        # RECOMMENDATIONS

        recommendations = (
            optimization_agent.recommend(
                recommended_model,
                carbon_result["carbon"],
                user_prompt
            )
        )

        st.subheader(
            "🌱 Optimization Recommendations"
        )

        for rec in recommendations:

            st.write(f"✅ {rec}")

        # SAVE LOGS

        save_log(
            prompt=user_prompt,
            response=output,
            model=recommended_model,
            tokens=total_tokens,
            carbon=carbon_result["carbon"],
            latency=latency,
            region=region
        )

        # STORE VECTOR DB

        store_interaction(
            user_prompt,
            output,
            carbon_result["carbon"]
        )

        st.success(
            "✅ Interaction logged successfully"
        )

# LOG ANALYTICS

st.markdown("---")

st.header("📄 Production Log Analysis")

if st.button("📊 Analyze Production Logs"):

    try:

        df = pd.read_json(
            "data/logs/usage_logs.json"
        )

        st.dataframe(df)

        summary = (
            summary_agent.summarize_logs(df)
        )

        st.subheader(
            "🧠 AI Generated Summary"
        )

        st.write(summary)

        st.subheader("📈 Token Usage")

        st.bar_chart(df["tokens"])

        st.subheader(
            "🌍 Carbon Emissions"
        )

        st.bar_chart(df["carbon"])

        st.subheader(
            "🤖 Model Usage"
        )

        st.bar_chart(
            df["model"].value_counts()
        )

        st.subheader(
            "🌎 Region Usage"
        )

        st.bar_chart(
            df["region"].value_counts()
        )

    except Exception as e:

        st.error(e)

# FOOTER

st.markdown("---")

st.caption(
    """
    🌱 GreenPrompt AI

    Enterprise AI Sustainability Platform

    Built using:
    Streamlit + LangChain + ChromaDB + RAG
    """
)