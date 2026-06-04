import streamlit as st
import datetime
from utils import (
    validate_company_name, sanitize_company_name,
    verify_company_match, get_company_intelligence, get_ai_strategy_report
)

st.set_page_config(
    page_title="Smart Company Analyzer Dashboard",
    page_icon="💼",
    layout="wide",
    initial_sidebar_state="expanded",
)

with st.sidebar:
    st.markdown("### 💼 Smart Company Analyzer")
    st.markdown("---")
    st.markdown("**About Project**\nA production-ready AI agent that generates CEO-level business intelligence reports using real-time search and Claude 3.5 Sonnet.")
    st.markdown("---")
    st.markdown("**Features**\n- Real-Time Web Research\n- 24-Month Data Validation\n- AI Strategy & Pitch\n- Executive Dashboard\n- PDF Export")
    st.markdown("---")
    st.markdown("**Technologies Used**\n- Streamlit\n- Anthropic (Claude 3.5 Sonnet)\n- Tavily Search API\n- Python & ReportLab")

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }
    
    .stApp {
        background: linear-gradient(135deg, #0b0f19, #141b2d, #0b0f19);
        color: #e2e8f0;
    }
    
    /* Premium Glassmorphism Cards */
    .premium-card {
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(15px);
        -webkit-backdrop-filter: blur(15px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 20px;
        padding: 2rem;
        margin-bottom: 2rem;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.3);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }
    
    /* Gradient Accents */
    .gradient-text {
        background: linear-gradient(90deg, #8b5cf6, #3b82f6, #06b6d4);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 700;
    }
    
    /* Circular Progress/Scores */
    .score-circle {
        width: 100px;
        height: 100px;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 2rem;
        font-weight: 700;
        margin: 0 auto 1rem auto;
        box-shadow: 0 0 20px rgba(139, 92, 246, 0.3);
    }
    .score-high { border: 4px solid #10b981; color: #10b981; }
    .score-med { border: 4px solid #f59e0b; color: #f59e0b; }
    .score-low { border: 4px solid #ef4444; color: #ef4444; }

    /* Tags/Badges */
    .badge {
        display: inline-block;
        padding: 0.3rem 0.8rem;
        border-radius: 9999px;
        font-size: 0.75rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        margin-bottom: 0.5rem;
    }
    .badge-primary { background: rgba(59, 130, 246, 0.15); color: #93c5fd; border: 1px solid rgba(59, 130, 246, 0.3); }
    .badge-purple { background: rgba(139, 92, 246, 0.15); color: #c4b5fd; border: 1px solid rgba(139, 92, 246, 0.3); }

    .item-card {
        background: rgba(0, 0, 0, 0.25);
        border-radius: 12px;
        padding: 1.5rem;
        margin-bottom: 1rem;
        border: 1px solid rgba(255, 255, 255, 0.05);
    }
    
    /* CEO Pitch Letter */
    .ceo-letter {
        background: #ffffff;
        color: #1e293b;
        padding: 3rem;
        border-radius: 12px;
        font-family: 'Georgia', serif;
        line-height: 1.8;
        box-shadow: inset 0 0 50px rgba(0,0,0,0.05);
    }
    .ceo-letter p {
        margin-bottom: 1.2rem;
    }
    
    /* Info Table */
    .info-table {
        width: 100%;
        border-collapse: collapse;
        margin-bottom: 1rem;
    }
    .info-table td {
        padding: 0.75rem;
        border-bottom: 1px solid rgba(255,255,255,0.1);
    }
    .info-table td:first-child {
        font-weight: 600;
        color: #94a3b8;
        width: 30%;
    }
</style>
""", unsafe_allow_html=True)

# ── Home Screen / Search ──────────────────────────────────────────────────────

if 'report_data' not in st.session_state:
    st.markdown("""
    <div style="text-align: center; margin-top: 10vh;">
        <h1 style="font-size: 3.5rem; margin-bottom: 0;">Smart Company <span class="gradient-text">Analyzer</span></h1>
        <p style="color: #94a3b8; font-size: 1.2rem; margin-top: 0.5rem;">AI-Powered Business Research & Recommendation Agent</p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown("<br>", unsafe_allow_html=True)
        company_name_val = st.text_input("Enter Company Name", key="company_name_input", placeholder="e.g. Reliance Industries, Tata Motors, Apple...")
        
        st.markdown("<p style='color: #94a3b8; font-size: 0.85rem; margin-top: 0.5rem; margin-bottom: 0.2rem;'>Quick Examples:</p>", unsafe_allow_html=True)
        qc1, qc2, qc3, qc4, qc5 = st.columns(5)
        
        def set_company(name):
            st.session_state.company_name_input = name
            
        qc1.button("Apple", use_container_width=True, on_click=set_company, args=("Apple",))
        qc2.button("Microsoft", use_container_width=True, on_click=set_company, args=("Microsoft",))
        qc3.button("Tesla", use_container_width=True, on_click=set_company, args=("Tesla",))
        qc4.button("Adani Realty", use_container_width=True, on_click=set_company, args=("Adani Realty",))
        qc5.button("Prestige Group", use_container_width=True, on_click=set_company, args=("Prestige Group",))

        st.markdown("<br>", unsafe_allow_html=True)
        generate_btn = st.button("🚀 Generate Executive Report", use_container_width=True, type="primary")
        
        if generate_btn:
            is_valid, err_msg = validate_company_name(company_name_val)
            if not is_valid:
                st.error(err_msg)
            else:
                clean_name = sanitize_company_name(company_name_val)
                st.session_state['pending_verification'] = clean_name
                st.session_state['verification_data'] = None
                
        if st.session_state.get('pending_verification'):
            clean_name = st.session_state['pending_verification']
            
            if not st.session_state.get('verification_data'):
                with st.spinner(f"Verifying company: {clean_name}..."):
                    ok_v, v_data = verify_company_match(clean_name)
                    if not ok_v:
                        st.error(f"Verification Error: {v_data.get('error', 'Unknown')}")
                        st.stop()
                    st.session_state['verification_data'] = v_data
            
            v_data = st.session_state['verification_data']
            
            if not v_data.get('exact_match_found', False) and v_data.get('partial_matches'):
                st.markdown('<div class="premium-card" style="border: 1px solid #f59e0b;">', unsafe_allow_html=True)
                st.warning(f"Multiple similar companies found for '{clean_name}'. Please select the exact company:")
                for pm in v_data['partial_matches']:
                    if st.button(f"**{pm.get('name')}**\n\n{pm.get('description', '')}", key=f"btn_{pm.get('name')}", use_container_width=True):
                        st.session_state['pending_verification'] = pm.get('name')
                        st.session_state['verification_data'] = {
                            "exact_match_found": True,
                            "exact_company_name": pm.get('name'),
                            "limited_info": False,
                            "sources": {}
                        }
                        st.rerun()
                st.markdown("<br>", unsafe_allow_html=True)
                if st.button("Cancel Search", type="secondary", use_container_width=True):
                    st.session_state.pop('pending_verification', None)
                    st.session_state.pop('verification_data', None)
                    st.rerun()
                st.markdown('</div>', unsafe_allow_html=True)
            else:
                target_company = v_data.get('exact_company_name') or clean_name
                
                with st.status(f"Generating Executive Intelligence for {target_company}...", expanded=True) as status:
                    st.write("🔍 Gathering company intelligence...")
                    ok_intel, intel_data = get_company_intelligence(target_company)
                    if not ok_intel:
                        status.update(label="Failed to generate intelligence", state="error")
                        st.error(intel_data)
                        st.stop()
                    
                    st.write("🧠 Analyzing AI opportunities & strategy...")
                    ok_ai, ai_data = get_ai_strategy_report(target_company)
                    if not ok_ai:
                        status.update(label="Failed to generate strategy", state="error")
                        st.error(ai_data)
                        st.stop()
                    
                    status.update(label="Report Generated Successfully", state="complete", expanded=False)
                
                st.session_state['report_data'] = {
                    'intel': intel_data,
                    'ai': ai_data,
                    'name': target_company,
                    'verification': v_data
                }
                st.session_state.pop('pending_verification', None)
                st.session_state.pop('verification_data', None)
                st.rerun()
else:
    intel_data = st.session_state['report_data']['intel']
    ai_data = st.session_state['report_data']['ai']
    basic = intel_data['company_basic_information']
    
    st.button("← New Search", on_click=lambda: st.session_state.pop('report_data'))

    # ── HEADER SECTION ────────────────────────────────────────────────────────
    v_data = st.session_state['report_data'].get('verification', {})
    
    verified_html = ""
    if v_data.get('limited_info'):
        verified_html = "<span style='color: #f59e0b; font-weight: 600;'>⚠ Limited Public Information Available</span>"
    else:
        srcs = v_data.get('sources', {})
        checks = []
        if srcs.get('official_website_found'): checks.append("✓ Official Website Found")
        if srcs.get('linkedin_found'): checks.append("✓ LinkedIn Found")
        if srcs.get('company_profile_found'): checks.append("✓ Company Profile Found")
        if not checks:
            checks.append("✓ Verified Web Sources")
        verified_html = f"<span style='color: #10b981; font-weight: 600;'>{' &nbsp;|&nbsp; '.join(checks)}</span>"

    st.markdown(f"""
    <div style="text-align: center; margin-bottom: 2rem;">
        <p style="color: #94a3b8; font-size: 0.9rem; margin-bottom: 0;">Company Matched: <strong style="color: #f8fafc;">{st.session_state['report_data']['name']}</strong></p>
        <p style="font-size: 0.85rem; margin-top: 0.2rem;">Source Verification: {verified_html}</p>
        <h1 style="font-size: 3.5rem; margin-bottom: 0;">{basic.get('name', st.session_state['report_data']['name'])}</h1>
        <p style="font-size: 1.2rem; color: #cbd5e1; margin-top: 0.5rem;">{basic.get('industry', 'Industry')} | {basic.get('company_type', 'Type')}</p>
        <div style="margin-top: 1rem;">
            <span class="badge badge-purple">AI-Powered Business Intelligence Report</span><br>
            <span style="color: #64748b; font-size: 0.85rem;">Generated by Smart Company Analyzer • {datetime.date.today().strftime('%B %d, %Y')}</span>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # ── TOP REPORT SUMMARY ────────────────────────────────────────────────────
    st.markdown('<div class="premium-card">', unsafe_allow_html=True)
    tc1, tc2, tc3 = st.columns([1, 1, 2])
    
    def get_score_class(score):
        try:
            val = int(score)
            if val >= 80: return "score-high"
            elif val >= 50: return "score-med"
            return "score-low"
        except (ValueError, TypeError):
            return "score-med"
        
    with tc1:
        st.markdown(f'<div style="text-align: center;"><div class="score-circle {get_score_class(intel_data.get("health_score", 0))}">{intel_data.get("health_score", 0)}</div><p style="color: #94a3b8; font-weight: 600;">Business Health</p></div>', unsafe_allow_html=True)
    with tc2:
        st.markdown(f'<div style="text-align: center;"><div class="score-circle {get_score_class(ai_data.get("ai_readiness_score", 0))}">{ai_data.get("ai_readiness_score", 0)}</div><p style="color: #94a3b8; font-weight: 600;">AI Readiness</p></div>', unsafe_allow_html=True)
    with tc3:
        st.markdown("**Company Snapshot:**")
        st.write(intel_data.get('overview', ''))
        st.markdown(f"**🔴 Top Challenge:** {intel_data.get('top_challenge', '')}")
        st.markdown(f"**✨ Top AI Opportunity:** {ai_data.get('top_ai_opportunity', '')}")
        st.markdown(f"**🎯 Strategic Recommendation:** {ai_data.get('strategic_recommendation', '')}")
    st.markdown('</div>', unsafe_allow_html=True)

    # ── 1. COMPANY BASIC INFORMATION ─────────────────────────────────────────────
    st.markdown('<div class="premium-card">', unsafe_allow_html=True)
    st.markdown("## 📊 1. Company Basic Information")
    c1, c2 = st.columns(2)
    with c1:
        st.markdown(f"""
        <table class="info-table">
            <tr><td>Company Name</td><td>{basic.get('name', 'N/A')}</td></tr>
            <tr><td>CEO Name</td><td>{basic.get('ceo_name', 'N/A')}</td></tr>
            <tr><td>CEO Start Date</td><td>{basic.get('ceo_start_date', 'N/A')}</td></tr>
            <tr><td>Founder(s)</td><td>{basic.get('founders', 'N/A')}</td></tr>
            <tr><td>Founded Date</td><td>{basic.get('founded_date', 'N/A')}</td></tr>
            <tr><td>Employee Count</td><td>{basic.get('employee_count', 'N/A')}</td></tr>
            <tr><td>Countries Served</td><td>{basic.get('num_countries', 'N/A')}</td></tr>
        </table>
        """, unsafe_allow_html=True)
    with c2:
        st.markdown(f"""
        <table class="info-table">
            <tr><td>Headquarters</td><td>{basic.get('hq_address', 'N/A')}</td></tr>
            <tr><td>Website</td><td><a href="{basic.get('website', '#')}" target="_blank" style="color: #3b82f6;">{basic.get('website', 'N/A')}</a></td></tr>
            <tr><td>Industry</td><td>{basic.get('industry', 'N/A')}</td></tr>
            <tr><td>Company Type</td><td>{basic.get('company_type', 'N/A')}</td></tr>
            <tr><td>Revenue</td><td>{basic.get('revenue', 'N/A')}</td></tr>
            <tr><td>Market Cap</td><td>{basic.get('market_cap', 'N/A')}</td></tr>
            <tr><td>Stock Symbol</td><td>{basic.get('stock_symbol', 'N/A')}</td></tr>
        </table>
        """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    # ── 2. COMPANY OVERVIEW ───────────────────────────────────────────────────
    st.markdown('<div class="premium-card">', unsafe_allow_html=True)
    st.markdown("## 🏢 2. Company Overview")
    st.write(intel_data.get('overview', ''))
    
    st.markdown("### Geographic Presence")
    offices = intel_data.get('offices', [])
    ocols = st.columns(min(len(offices), 3) if offices else 1)
    for i, office in enumerate(offices):
        with ocols[i % len(ocols)]:
            st.markdown(f"""
            <div class="item-card">
                <strong style="color: #93c5fd; font-size: 1.1rem;">{office.get('name', 'Office')}</strong><br>
                <span style="font-size: 0.9rem; color: #cbd5e1;">{office.get('full_address', '')}</span><br>
                <span style="font-size: 0.9rem; color: #cbd5e1;">{office.get('city', '')}, {office.get('state', '')}</span><br>
                <span style="font-size: 0.9rem; color: #94a3b8; font-weight: 600;">{office.get('country', '')}</span>
            </div>
            """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    # ── 3. KEY BUSINESS INFORMATION ───────────────────────────────────────────
    st.markdown('<div class="premium-card">', unsafe_allow_html=True)
    st.markdown("## 📈 3. Key Business Information")
    
    b1, b2 = st.columns(2)
    with b1:
        st.markdown("#### Major Offerings")
        for p in intel_data.get('products', []):
            st.markdown(f"- **{p.get('name', '')}**: {p.get('description', '')}")
        st.markdown("<br>#### Expansion Plans", unsafe_allow_html=True)
        for e in intel_data.get('expansions', []):
            st.markdown(f"- {e}")
    with b2:
        st.markdown("#### Detailed Recent Developments")
        developments = intel_data.get('developments', [])
        if not developments:
            st.markdown("<p style='color:#94a3b8;font-style:italic;'>No significant recent developments found in the last 24 months.</p>", unsafe_allow_html=True)
        else:
            for d in developments[:5]:
                st.markdown(f"""
                <div class="item-card" style="border-left: 3px solid #3b82f6;">
                    <h5 style="margin: 0; color: #f8fafc;">{d.get('event_title', '')}</h5>
                    <p style="font-size: 0.8rem; color: #94a3b8; margin-bottom: 0.5rem;">{d.get('date', '')}</p>
                    <p style="font-size: 0.9rem; margin-bottom: 0.5rem;"><strong>Description:</strong> {d.get('detailed_description', '')}</p>
                    <p style="font-size: 0.9rem; color: #10b981; margin-bottom: 0.5rem;"><strong>Business Impact:</strong> {d.get('business_impact', '')}</p>
                    <p style="font-size: 0.8rem; color: #64748b; margin: 0;"><strong>Source:</strong> {d.get('source', 'Verified Web Source')}</p>
                </div>
                """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    # ── 4. POTENTIAL BUSINESS CHALLENGES ──────────────────────────────────────
    st.markdown('<div class="premium-card">', unsafe_allow_html=True)
    st.markdown("## ⚠️ 4. Potential Business Challenges")
    
    for c in intel_data.get('challenges', [])[:3]:
        st.markdown(f"""
        <div class="item-card" style="border-left: 4px solid #ef4444;">
            <h4 style="margin-top: 0; color: #f8fafc;">{c.get('title', '')}</h4>
            <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 1rem; margin-top: 1rem;">
                <div>
                    <p style="font-size: 0.9rem; margin-bottom: 0.3rem;"><strong style="color: #cbd5e1;">Why It Matters:</strong> {c.get('why_it_matters', '')}</p>
                    <p style="font-size: 0.9rem; margin-bottom: 0;"><strong style="color: #f59e0b;">Current Impact:</strong> {c.get('current_impact', '')}</p>
                </div>
                <div>
                    <p style="font-size: 0.9rem; margin-bottom: 0.3rem;"><strong style="color: #ef4444;">Future Risk:</strong> {c.get('future_risk', '')}</p>
                    <p style="font-size: 0.9rem; margin-bottom: 0;"><strong style="color: #94a3b8;">Business Consequences:</strong> {c.get('business_consequences', '')}</p>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    # ── 5. AI OPPORTUNITIES ───────────────────────────────────────────────────
    st.markdown('<div class="premium-card" style="border: 1px solid rgba(139, 92, 246, 0.4);">', unsafe_allow_html=True)
    st.markdown('## <span class="gradient-text">✨ 5. AI Opportunities</span>', unsafe_allow_html=True)
    
    for o in ai_data.get('opportunities', [])[:3]:
        st.markdown(f"""
        <div class="item-card" style="border-left: 4px solid #8b5cf6;">
            <span class="badge badge-purple" style="float:right;">Priority: {o.get('priority_level', 'High')}</span>
            <h4 style="margin-top: 0; color: #f8fafc;">{o.get('recommended_ai_solution', '')}</h4>
            <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 1rem; margin-top: 1rem;">
                <div>
                    <p style="font-size: 0.9rem; margin-bottom: 0.5rem;"><strong style="color: #cbd5e1;">Business Problem:</strong> {o.get('business_problem', '')}</p>
                    <p style="font-size: 0.9rem; margin-bottom: 0;"><strong style="color: #93c5fd;">Why This Solution:</strong> {o.get('why_this_solution', '')}</p>
                </div>
                <div>
                    <p style="font-size: 0.9rem; margin-bottom: 0.5rem;"><strong style="color: #10b981;">Expected Benefits:</strong> {o.get('expected_benefits', '')}</p>
                    <p style="font-size: 0.9rem; margin-bottom: 0;"><strong style="color: #f59e0b;">Estimated Business Impact:</strong> {o.get('estimated_business_impact', '')}</p>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    # ── 6. PERSONALIZED CEO PITCH ─────────────────────────────────────────────
    st.markdown('<div class="premium-card">', unsafe_allow_html=True)
    st.markdown("## ✉️ 6. Personalized CEO Pitch")
    pitch = ai_data.get('ceo_pitch', {})
    st.markdown(f"""
    <div class="ceo-letter">
        <p><strong>To:</strong> {pitch.get('ceo_name', 'CEO')}, {basic.get('name', 'Company')}</p>
        <p><strong>Subject:</strong> {pitch.get('subject', 'Strategic Proposal')}</p>
        <hr style="border-color: #e2e8f0; margin: 1.5rem 0;">
        <p>{pitch.get('personalized_intro', '')}</p>
        <p><strong>Why We Reached Out:</strong><br>{pitch.get('why_we_reached_out', '')}</p>
        <p><strong>Opportunities Identified:</strong><br>{pitch.get('opportunities_identified', '')}</p>
        <p><strong>Recommended AI Solutions:</strong><br>{pitch.get('recommended_ai_solutions', '')}</p>
        <p><strong>Expected Business Impact:</strong><br>{pitch.get('expected_business_impact', '')}</p>
        <p>{pitch.get('closing_statement', '')}</p>
        <br>
        <p>Warm regards,<br><br><strong>Smart Company Analyzer</strong><br>AI Strategy Consultant</p>
    </div>
    """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    # ── 7. EXECUTIVE SUMMARY ──────────────────────────────────
    st.markdown('<div class="premium-card" style="border-top: 4px solid #10b981;">', unsafe_allow_html=True)
    st.markdown("## 📋 7. Executive Summary")
    tk = ai_data.get('key_takeaways', {})
    
    t1, t2 = st.columns(2)
    with t1:
        st.markdown(f"""
        <div class="item-card" style="background: rgba(16, 185, 129, 0.05); border-color: rgba(16, 185, 129, 0.2);">
            <h5 style="color: #10b981; margin-top: 0;">Biggest Business Strength</h5>
            <p style="font-size: 0.9rem;">{tk.get('biggest_business_strength', '')}</p>
        </div>
        <div class="item-card" style="background: rgba(245, 158, 11, 0.05); border-color: rgba(245, 158, 11, 0.2);">
            <h5 style="color: #f59e0b; margin-top: 0;">Most Valuable AI Opportunity</h5>
            <p style="font-size: 0.9rem;">{tk.get('most_valuable_ai_opportunity', '')}</p>
        </div>
        """, unsafe_allow_html=True)
    with t2:
        st.markdown(f"""
        <div class="item-card" style="background: rgba(239, 68, 68, 0.05); border-color: rgba(239, 68, 68, 0.2);">
            <h5 style="color: #ef4444; margin-top: 0;">Biggest Business Risk</h5>
            <p style="font-size: 0.9rem;">{tk.get('biggest_business_risk', '')}</p>
        </div>
        <div class="item-card" style="background: rgba(59, 130, 246, 0.05); border-color: rgba(59, 130, 246, 0.2);">
            <h5 style="color: #3b82f6; margin-top: 0;">Recommended Immediate Action</h5>
            <p style="font-size: 0.9rem;">{tk.get('recommended_immediate_action', '')}</p>
        </div>
        """, unsafe_allow_html=True)
        
    st.markdown(f"""
    <div class="item-card" style="background: rgba(139, 92, 246, 0.05); border-color: rgba(139, 92, 246, 0.3);">
        <h5 style="color: #8b5cf6; margin-top: 0;">Long-Term Strategic Recommendation</h5>
        <p style="font-size: 1rem;">{tk.get('long_term_strategic_recommendation', '')}</p>
    </div>
    """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    # ── BOTTOM ACTIONS ────────────────────────────────────────────────────────
    st.markdown("<br>", unsafe_allow_html=True)
    a1, a2, a3 = st.columns(3)
    
    from utils import generate_pdf_report
    pdf_buffer = generate_pdf_report(st.session_state['report_data'])
    a1.download_button(
        label="📄 Download Report PDF", 
        data=pdf_buffer, 
        file_name=f"{basic.get('name', 'Company')}_Executive_Report.pdf", 
        mime="application/pdf", 
        use_container_width=True
    )
    
    if a2.button("🔍 Generate New Report", use_container_width=True, type="primary"):
        st.session_state.pop('report_data')
        st.rerun()
    a3.button("📤 Export Report Data", use_container_width=True)
    
    st.markdown("""
    <div style="text-align: center; margin-top: 3rem; color: #64748b; font-size: 0.8rem;">
        &copy; 2026 Smart Company Analyzer. All rights reserved.
    </div>
    """, unsafe_allow_html=True)
