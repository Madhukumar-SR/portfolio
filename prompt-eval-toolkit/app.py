import streamlit as st,json,time
from core import score
from llm import available,ask
st.set_page_config(page_title='PromptLab | Evaluation toolkit',page_icon='🧪',layout='wide')
st.title('PromptLab · Prompt evaluation');st.caption('Compare prompt versions using the same input and an explicit evaluation rule.')
if 'versions' not in st.session_state:st.session_state.versions=[]
with st.sidebar:
    st.header('Prompt library');name=st.text_input('Version name');prompt=st.text_area('System prompt')
    if st.button('Save version') and name.strip() and prompt.strip():
        st.session_state.versions.append({'name':name,'prompt':prompt});st.success('Saved in this session.')
    st.download_button('Export prompt library',json.dumps(st.session_state.versions,indent=2),'prompts.json','application/json')
for v in st.session_state.versions:st.write(v['name'],v['prompt'])
input_text=st.text_area('Test input','Classify: The product arrived on time and works great.')
expected=st.text_input('Expected output','positive');mode=st.selectbox('Scoring rule',['exact','contains','json'])
if not available():st.info('Configure LLM_API_KEY and LLM_MODEL for model comparisons. Manual evaluation below is available without a key.')
if st.button('Run comparison',disabled=not available() or not st.session_state.versions or not expected.strip(),type='primary'):
    results=[]
    for v in st.session_state.versions[:8]:
        t=time.monotonic()
        try:
            out=ask(v['prompt'],input_text);results.append({'version':v['name'],'output':out,'pass':score(out,expected,mode),'seconds':round(time.monotonic()-t,2)})
        except Exception:results.append({'version':v['name'],'output':'LLM request failed','pass':None,'seconds':round(time.monotonic()-t,2)})
    st.session_state['results']=results
if 'results' in st.session_state:
    st.dataframe(st.session_state.results,use_container_width=True);st.download_button('Export results',json.dumps(st.session_state.results,indent=2),'evaluation.json','application/json')
st.divider();st.subheader('Manual output evaluator');manual=st.text_area('Paste an actual model response')
if st.button('Evaluate pasted output') and expected.strip():st.metric('Rule match',f'{score(manual,expected,mode)}/1')
st.caption('A rule match is not a general accuracy score. Prompts and results are session-local.')
