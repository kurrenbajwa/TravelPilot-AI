from pathlib import Path
import streamlit as st

ROOT = Path(__file__).resolve().parent
st.set_page_config(page_title='TravelPilot AI', page_icon='✈️', layout='wide')
st.title('✈️ TravelPilot AI')
st.caption('CS4680 • Multi-agent travel planning • Project demonstration')
st.info('This dashboard displays saved project artifacts from the original Claude Code, Codex and Herdr workflow. It does not execute agents or make bookings.')
a,b,c=st.columns(3)
a.metric('Agent roles',5)
b.metric('Trip duration','5 days')
c.metric('Target budget','$1,200')

def show(path):
    p=ROOT/path
    if p.is_file():
        st.markdown(p.read_text(encoding='utf-8',errors='replace'))
    else:
        st.warning(f'Project artifact not found: {path}')

pages=['Final itinerary','Research & budget','Agent architecture','Revision history','Baseline comparison']
page=st.sidebar.radio('Explore project',pages)
if page=='Final itinerary':
    show('output/final.md')
elif page=='Research & budget':
    a,b=st.tabs(['Research','Budget'])
    with a: show('output/research.md')
    with b: show('output/budget.md')
elif page=='Agent architecture':
    st.markdown('**Coordinator → Researcher / Budget analyst / Planner → Reviewer → Revisions**')
    show('WORKFLOW.md')
    for folder in ['agents','tasks']:
        st.subheader(folder.title())
        for p in sorted((ROOT/folder).glob('*.md')):
            with st.expander(p.name): show(p.relative_to(ROOT))
elif page=='Revision history':
    version=st.radio('Iteration',[1,2,3],horizontal=True)
    a,b=st.columns(2)
    with a:
        st.subheader('Itinerary')
        show(f'output/itinerary_v{version}.md')
    with b:
        st.subheader('Reviewer feedback')
        show(f'output/review_v{version}.md')
else:
    a,b,c=st.tabs(['Comparison','Baseline prompt','Baseline result'])
    with a: show('baseline/comparison.md')
    with b: show('baseline/prompt.md')
    with c: show('baseline/result.md')
