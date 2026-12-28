import streamlit as st,pandas as pd
from core import SCHEMA,PRESETS,run
from llm import available,ask
st.set_page_config(page_title='QueryPilot | Text-to-SQL',page_icon='📊',layout='wide')
from ui import header
header()
a,b,c=st.columns(3);a.metric('Synthetic records',240);b.metric('Regions',4);c.metric('Access','Read-only')
with st.sidebar:
    st.header('Data catalog');st.code(SCHEMA,language='sql');st.caption('SQLite sandbox. No real customer data.')
    st.write('LLM: '+('configured' if available() else 'not configured'))
left,right=st.columns([1,1.3])
with left:
    st.subheader('Query editor')
    mode=st.radio('Mode',['Example question','Write SQL','LLM-generated SQL'])
    if mode=='Example question':
        sql=PRESETS[st.selectbox('Business question',list(PRESETS))]
        st.code(sql,language='sql')
    elif mode=='Write SQL':sql=st.text_area('SELECT query',PRESETS['Revenue by region'],height=180)
    else:
        q=st.text_input('Ask a business question')
        if st.button('Generate SQL',disabled=not available() or not q.strip()):
            try:st.session_state['sql']=ask('Return exactly one SQLite SELECT statement, no markdown. Use only '+SCHEMA+'. Never modify data.',q).strip().removeprefix(chr(96)*3+'sql').removesuffix(chr(96)*3).strip()
            except Exception:st.error('Generation failed.')
        sql=st.text_area('Inspect generated SQL',st.session_state.get('sql',''),height=180)
    if st.button('Run read-only query',type='primary',use_container_width=True):
        try:
            with st.spinner('Running query...'):
                cols,rows=run(sql);st.session_state['query_result']=(sql,pd.DataFrame(rows[:500],columns=cols))
        except Exception as e:st.error(str(e))
with right:
    st.subheader('Results workspace')
    if 'query_result' not in st.session_state:st.info('Choose an example and run it to see actual results.')
    else:
        last,df=st.session_state['query_result'];st.caption('Results from last executed query')
        st.metric('Displayed rows',len(df))
        table,visual,query=st.tabs(['Table','Visualization','Executed SQL'])
        with table:st.dataframe(df,use_container_width=True);st.download_button('Export CSV',df.to_csv(index=False),'query.csv','text/csv')
        with visual:
            if len(df.columns)==2 and len(df)>0 and pd.api.types.is_numeric_dtype(df.iloc[:,1]):st.bar_chart(df.set_index(df.columns[0]))
            else:st.info('Run a two-column category-and-number query to generate a chart.')
        with query:st.code(last,language='sql')
