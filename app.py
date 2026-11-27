import streamlit as st, pandas as pd, plotly.express as px, sqlite3
from sklearn.linear_model import LinearRegression
import numpy as np
st.set_page_config(page_title='UPI Pulse IQ',page_icon='💳',layout='wide')
st.markdown('''<style>.stApp{background:#100d20;color:#eee} [data-testid=stSidebar]{background:#211a38} [data-testid=stMetric]{background:#211a38;padding:20px;border-radius:16px;border:1px solid #49356b} h1,h2,h3{color:#ddd6fe!important}</style>''',unsafe_allow_html=True)
@st.cache_data
def load(): return pd.read_parquet('transactions.parquet')
d=load(); st.sidebar.title('◈ UPI Pulse IQ'); st.sidebar.caption('DAY 13 / 30 · FINTECH INTELLIGENCE')
y=st.sidebar.multiselect('Years',sorted(d.year.unique()),default=sorted(d.year.unique())); s=st.sidebar.multiselect('States',sorted(d.state.unique())); f=d[d.year.isin(y)]; f=f[f.state.isin(s)] if s else f
st.title('Digital payments intelligence'); st.caption('PhonePe Pulse · Historical aggregated platform data · Not nationwide UPI totals')
if f.empty: st.warning('Select at least one year'); st.stop()
f=f.assign(period=f.year.astype(str)+' Q'+f.quarter.astype(str)); a,b,c,e=st.columns(4); a.metric('Transactions',f'{f.transactions.sum()/1e9:,.2f} B'); b.metric('Reported value',f'₹{f.amount.sum()/1e12:,.2f} T' if f.amount.notna().all() else 'Unavailable'); c.metric('States / UTs',f.state.nunique()); e.metric('Quarters',f.period.nunique())
def chart(fig):
 fig.update_layout(template='plotly_dark',paper_bgcolor='#211a38',plot_bgcolor='#211a38',margin=dict(l=20,r=20,t=45,b=20)); st.plotly_chart(fig,use_container_width=True)
tabs=st.tabs(['Overview','Regional intelligence','Forecast','SQL lab','Data explorer'])
with tabs[0]:
 chart(px.line(f.groupby('period',as_index=False).transactions.sum(),x='period',y='transactions',markers=True,title='Quarterly payment volume',color_discrete_sequence=['#a78bfa']))
 chart(px.bar(f.groupby('category',as_index=False).transactions.sum(),x='category',y='transactions',color='category',title='Payment categories'))
with tabs[1]:
 g=f.groupby('state',as_index=False).transactions.sum().sort_values('transactions',ascending=False); chart(px.bar(g.head(15),x='transactions',y='state',orientation='h',title='Top regions',color='transactions',color_continuous_scale='Purples')); st.dataframe(g,use_container_width=True)
with tabs[2]:
 g=f.groupby(['year','quarter']).transactions.sum().sort_index(); x=np.array([a*4+b for a,b in g.index]).reshape(-1,1); v=g.values
 if len(v)>=8 and np.all(np.diff(x.ravel())==1):
  m=LinearRegression().fit(x[:-4],v[:-4]); pred=m.predict(x[-4:]); st.metric('Holdout MAE (last 4 quarters)',f'{np.abs(pred-v[-4:]).mean():,.0f}'); m.fit(x,v); future=m.predict([[x[-1,0]+1]])[0]; st.metric('Next quarter linear baseline',f'{max(0,future):,.0f}'); st.caption('Simple trend baseline; not a guaranteed forecast.'); chart(px.line(pd.DataFrame({'quarter':x[-4:,0],'actual':v[-4:],'predicted':pred}),x='quarter',y=['actual','predicted']))
 else: st.info('Select at least 8 consecutive quarters.')
with tabs[3]:
 queries=open('queries.sql').read().split(';'); queries=[q.strip() for q in queries if q.strip()]; q=st.selectbox('Business query',queries); st.code(q,language='sql'); con=sqlite3.connect(':memory:'); f.to_sql('payments',con,index=False); st.dataframe(pd.read_sql_query(q,con)); con.close()
with tabs[4]:
 st.dataframe(f,use_container_width=True); st.download_button('Export filtered CSV',f.to_csv(index=False),'payments.csv')
