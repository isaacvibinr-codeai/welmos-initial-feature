import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Set page configuration
st.set_page_config(layout="wide")

# Add custom CSS for light background
st.markdown(
    """
    <style>
    body {
        background-color: #f9f9f9;
        font-family: Arial, sans-serif;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# Initialize session state for storing ads
if "ads" not in st.session_state:
    st.session_state["ads"] = []

# Streamlit app title
st.title("🌟 Competitive Intelligence Engine for D2C Brands")

# Input form for ad data
st.header("📥 Input Competitor Ad Data")
with st.form("ad_input_form"):
    competitor_name = st.selectbox(
        "Select Competitor Brand",
        [
            "Mosaic Wellness",
            "Mamaearth",
            "Minimalist",
            "Beardo",
            "WOW Skin Science",
            "Plum Goodness",
            "Sugar Cosmetics"
        ]
    )
    ad_copy = st.text_area("Ad Copy")

    # Dropdown for creative type with "Other" option
    creative_type_options = [
        "UGC/Testimonial",
        "Founder-led",
        "Doctor authority",
        "Education-led",
        "Offer-driven",
        "Meme/Hook-heavy",
        "Product demo",
        "Other"
    ]
    creative_type = st.selectbox("Creative Type", creative_type_options)

    # Show text input if "Other" is selected
    if creative_type == "Other":
        creative_type = st.text_input("Specify Creative Type")

    offer_details = st.text_input("Offer Details (Optional)")
    uploaded_file = st.file_uploader("Upload Ad Media (Images/Videos)", type=["jpg", "png", "jpeg", "mp4"])
    submit_button = st.form_submit_button("Submit Ad")

    if submit_button:
        if competitor_name and ad_copy and creative_type:
            st.session_state["ads"].append({
                "Competitor Name": competitor_name,
                "Ad Copy": ad_copy,
                "Creative Type": creative_type,
                "Offer Details": offer_details,
                "Uploaded File": uploaded_file
            })
            st.success("Ad submitted successfully!")
        else:
            st.error("Please fill in all required fields.")

# Display submitted ads
if st.session_state["ads"]:
    st.header("📊 Submitted Ads")
    ads_df = pd.DataFrame(
        [
            {k: v.name if k == "Uploaded File" and v else v for k, v in ad.items()}
            for ad in st.session_state["ads"]
        ]
    )
    st.dataframe(ads_df)

    # Display uploaded media
    for ad in st.session_state["ads"]:
        if ad["Uploaded File"]:
            if ad["Uploaded File"].type.startswith("image"):
                st.image(ad["Uploaded File"], caption=ad["Uploaded File"].name)
            elif ad["Uploaded File"].type == "video/mp4":
                st.video(ad["Uploaded File"], format="video/mp4")

# Advanced rule-based classify_ad function
def classify_ad(ad_copy, creative_type, offer_details):
    # Detect category
    if any(keyword in ad_copy.lower() for keyword in ["skin", "glow", "cream"]):
        category = "Skincare"
    elif any(keyword in ad_copy.lower() for keyword in ["hair", "shampoo", "oil"]):
        category = "Haircare"
    elif any(keyword in ad_copy.lower() for keyword in ["beard", "grooming", "razor"]):
        category = "Men's Grooming"
    else:
        category = "Wellness"

    # Detect target audience
    if "men" in ad_copy.lower():
        target_audience = "Men"
    elif "women" in ad_copy.lower():
        target_audience = "Women"
    else:
        target_audience = "Unisex"

    # Detect emotional trigger
    if "trust" in ad_copy.lower():
        emotional_trigger = "Trust"
    elif "pain" in ad_copy.lower():
        emotional_trigger = "Pain-point"
    elif "expert" in ad_copy.lower():
        emotional_trigger = "Authority"
    elif "dream" in ad_copy.lower():
        emotional_trigger = "Aspirational"
    else:
        emotional_trigger = "Performance"

    # Detect funnel stage
    if "free" in offer_details.lower() or "trial" in offer_details.lower():
        funnel_stage = "TOFU"
    elif "discount" in offer_details.lower() or "%" in offer_details:
        funnel_stage = "MOFU"
    else:
        funnel_stage = "BOFU"

    # Calculate offer aggressiveness score
    offer_aggressiveness_score = 5
    if "%" in offer_details:
        try:
            offer_aggressiveness_score = min(10, int(offer_details.split("%")[0]))
        except ValueError:
            pass

    # Generate recommended counter strategy
    counter_strategy = f"Focus on {category} with a {emotional_trigger} angle targeting {target_audience}."

    return {
        "Category": category,
        "Target Audience": target_audience,
        "Emotional Trigger": emotional_trigger,
        "Funnel Stage": funnel_stage,
        "Offer Aggressiveness Score": offer_aggressiveness_score,
        "Counter Strategy": counter_strategy
    }

# Trend reach prediction module
def predict_trend_reach(ad_copy, offer_score):
    if offer_score >= 8:
        predicted_reach = 1200000
    elif 5 <= offer_score <= 7:
        predicted_reach = 650000
    else:
        predicted_reach = 250000

    # Simulate engagement rate based on emotional trigger
    if "trust" in ad_copy.lower():
        engagement_rate = "High"
    elif "pain" in ad_copy.lower():
        engagement_rate = "Moderate"
    else:
        engagement_rate = "Low"

    # Simulate competition intensity score
    competition_score = 7 if "discount" in ad_copy.lower() else 4

    # Suggest team effort level
    if competition_score >= 7:
        effort_level = "Aggressive Campaign Needed"
    elif 4 <= competition_score < 7:
        effort_level = "Moderate"
    else:
        effort_level = "Low"

    return {
        "Predicted Reach": predicted_reach,
        "Engagement Estimate": engagement_rate,
        "Competition Score": competition_score,
        "Team Effort Recommendation": effort_level
    }

# Display classification results
if st.session_state["ads"]:
    st.header("🧠 Classification Results")
    for ad in st.session_state["ads"]:
        results = classify_ad(ad["Ad Copy"], ad["Creative Type"], ad["Offer Details"])
        trend_results = predict_trend_reach(ad["Ad Copy"], results["Offer Aggressiveness Score"])

        st.subheader(f"Results for Ad: {ad['Ad Copy'][:30]}...")
        st.metric(label="Funnel Stage", value=results["Funnel Stage"])
        st.metric(label="Offer Score", value=results["Offer Aggressiveness Score"])
        st.metric(label="Emotional Trigger", value=results["Emotional Trigger"])
        st.metric(label="Predicted Reach", value=f"{trend_results['Predicted Reach']:,}")
        st.metric(label="Competition Score", value=trend_results["Competition Score"])
        st.write(f"**Category**: {results['Category']}")
        st.write(f"**Target Audience**: {results['Target Audience']}")
        st.write(f"**Counter Strategy**: {results['Counter Strategy']}")
        st.write(f"**Team Effort Recommendation**: {trend_results['Team Effort Recommendation']}")

# Bar chart visualization
if st.session_state["ads"]:
    st.header("📊 Offer Aggressiveness Visualization")
    scores = [classify_ad(ad["Ad Copy"], ad["Creative Type"], ad["Offer Details"])["Offer Aggressiveness Score"] for ad in st.session_state["ads"]]
    fig, ax = plt.subplots()
    ax.bar(range(len(scores)), scores, color="skyblue")
    ax.set_title("Offer Aggressiveness Scores")
    ax.set_xlabel("Ads")
    ax.set_ylabel("Score (1-10)")
    st.pyplot(fig)

# Downloadable report
if st.session_state["ads"]:
    st.header("📄 Download Strategy Report")
    report_content = ""
    for ad in st.session_state["ads"]:
        results = classify_ad(ad["Ad Copy"], ad["Creative Type"], ad["Offer Details"])
        trend_results = predict_trend_reach(ad["Ad Copy"], results["Offer Aggressiveness Score"])
        report_content += f"Ad Copy: {ad['Ad Copy']}\n"
        report_content += f"Category: {results['Category']}\n"
        report_content += f"Target Audience: {results['Target Audience']}\n"
        report_content += f"Emotional Trigger: {results['Emotional Trigger']}\n"
        report_content += f"Funnel Stage: {results['Funnel Stage']}\n"
        report_content += f"Offer Score: {results['Offer Aggressiveness Score']}\n"
        report_content += f"Predicted Reach: {trend_results['Predicted Reach']:,}\n"
        report_content += f"Competition Score: {trend_results['Competition Score']}\n"
        report_content += f"Team Effort Recommendation: {trend_results['Team Effort Recommendation']}\n"
        report_content += f"Counter Strategy: {results['Counter Strategy']}\n"
        report_content += "\n" + ("-" * 50) + "\n"

    st.download_button(
        label="Download Strategy Report",
        data=report_content,
        file_name="strategy_report.txt",
        mime="text/plain"
    )

# Welmos Chatbot
st.header("🤖 Meet Welmos – Your Strategy Assistant")
user_query = st.text_input("Ask Welmos for ideas")
if st.button("Get Ideas"):
    if "instagram" in user_query.lower():
        st.write("- Idea 1: Create engaging Instagram reels with trending audio.")
        st.write("- Idea 2: Collaborate with micro-influencers for authentic content.")
        st.write("Why this could work: Instagram reels have high organic reach potential, and influencer collaborations build trust.")
    elif "ugc" in user_query.lower():
        st.write("- Idea 1: Encourage customers to share testimonials.")
        st.write("- Idea 2: Run a contest for the best user-generated content.")
        st.write("Why this could work: UGC builds authenticity and social proof.")
    elif "discount" in user_query.lower():
        st.write("- Idea 1: Offer bundle discounts to increase average order value.")
        st.write("- Idea 2: Create limited-time flash sales.")
        st.write("Why this could work: Discounts create urgency and drive conversions.")
    elif "viral" in user_query.lower():
        st.write("- Idea 1: Use emotional storytelling in your campaigns.")
        st.write("- Idea 2: Leverage trending challenges to boost visibility.")
        st.write("Why this could work: Emotional content resonates with audiences and encourages sharing.")
    else:
        st.write("- Idea 1: Focus on consistent branding across platforms.")
        st.write("- Idea 2: Use data-driven insights to refine targeting.")
        st.write("Why this could work: A strong brand presence and data-backed strategies ensure long-term growth.")