import streamlit as st, pandas as pd
from core import SCHEMA,PRESETS,run
from llm import available,ask
st.set_page_config(page_title='QueryPilot | Text-to-SQL',page_icon='📊',layout='wide')
st.title('QueryPilot · Natural language to SQL');st.caption('Read-only synthetic retail database · SQLite sandbox')
st.code(SCHEMA,language='sql');st.write('240 synthetic rows. No external database or sensitive data.')
mode=st.radio('Query mode',['Example question','Write SQL','LLM-generated SQL'],horizontal=True)
if mode=='Example question':sql=PRESETS[st.selectbox('Choose a question',list(PRESETS))]
elif mode=='Write SQL':sql=st.text_area('SELECT query',PRESETS['Revenue by region'])
else:
    st.info('Requires LLM_API_KEY and LLM_MODEL configured on server.')
    q=st.text_input('Ask a business question')
    if st.button('Generate SQL',disabled=not available() or not q.strip()):
        try:st.session_state['sql']=ask('Return exactly one SQLite SELECT statement, no markdown. Use only this schema: '+SCHEMA+'. Never modify data.',q).strip().removeprefix(chr(96)*3+'sql').removesuffix(chr(96)*3).strip()
        except Exception:st.error('Generation failed.')
    sql=st.text_area('Inspect or edit generated SQL',st.session_state.get('sql',''))
st.code(sql,language='sql')
if st.button('Run read-only query',type='primary'):
    try:
        cols,rows=run(sql);df=pd.DataFrame(rows[:500],columns=cols);st.dataframe(df,use_container_width=True);st.caption(f'{len(df)} displayed rows (maximum 500)');st.download_button('Download CSV',df.to_csv(index=False),'query.csv','text/csv')
        if len(cols)==2 and len(df)>0 and pd.api.types.is_numeric_dtype(df[cols[1]]):st.bar_chart(df.set_index(cols[0]))
    except Exception as e:st.error(str(e))
