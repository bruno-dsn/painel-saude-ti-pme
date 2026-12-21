import streamlit as st
import pandas as pd
from saude import ATIVOS, CENARIOS, avaliar, serie

st.set_page_config(page_title="Pulso • Operações", layout="wide")
st.markdown("""<style>
.block-container{max-width:1120px;padding-top:3.8rem}
h1,h2,h3{letter-spacing:-.03em}
[data-testid=stMetric]{border:1px solid #30515f;border-radius:12px;padding:12px 18px;background:linear-gradient(125deg,#173339,#142433)}
[data-testid=stMetricValue]{color:#70eed2}
[data-testid=stCaptionContainer]{color:#abc7d4}
</style>""",unsafe_allow_html=True)
st.caption('🟢  AURORA    /    OPERAÇÕES DE TI     •     EMPRESA FICTÍCIA     /     09:15 UTC')
st.title('Saúde da infraestrutura')
caso = st.radio('Cenário', CENARIOS, index=1, horizontal=True)
with st.expander('Ajustar alertas e validade das leituras'):
    a, b, c = st.columns(3)
    limite = a.slider('Espaço livre mínimo (%)', 5, 30, 15)
    janela = b.slider('Amostras consecutivas', 2, 8, 3)
    validade = c.slider('Validade (min)', 1, 12, 3)
    st.write('Uma amostra por minuto. Com persistência, o alerta fica crítico em até metade do limite. A idade máxima é inclusiva.')
linhas, eventos = [], {}
for ativo, (tipo, servico, backup) in ATIVOS.items():
    dados = serie(ativo, caso)
    x = dados[-1]
    estado, n, eventos[ativo] = avaliar(dados, limite, janela, validade, tipo in ('Servidor','Estação'))
    linhas.append({'Ativo':ativo,'Tipo':tipo,'Estado':estado,'Serviço':servico,
                   'Verificação':'Desconhecida' if estado=='Sem dados' else 'Disponível',
                   'Livre':f"{x['livre']}%" if x['livre'] is not None else '—',
                   'Coleta UTC':f"09:{x['minuto']:02}",'Sequência':n})
prioridades = sorted([r for r in linhas if r['Estado']!='Saudável'],
                      key=lambda r: ['Crítico','Sem dados','Atenção'].index(r['Estado']))
validos = sum(r['Estado']!='Sem dados' for r in linhas)
aviso = '  ·  '.join(r['Ativo']+' / '+r['Estado'] for r in prioridades)
st.info(f"Cobertura de {validos}/4 ativos   •   "+(aviso or 'Todas as verificações estão em dia'))
for col, nome, valor in zip(st.columns(4), ['Serviços disponíveis','Alertas de disco','Sem dados','Janela'],
                           [f'{validos} de 4',len(prioridades)+validos-4,4-validos,f'{janela} leituras']):
    col.metric(nome, valor)
st.subheader('Inventário')
st.dataframe(linhas,hide_index=True,width='stretch')
st.caption('Sequência = leituras consecutivas de disco no limite ou abaixo. — indica métrica ausente. Disponibilidade representa o último teste válido.')
ativo = st.selectbox('Inspecionar ativo', ATIVOS.keys(), key=caso)
r = next(row for row in linhas if row['Ativo']==ativo)
dados = serie(ativo,caso)
st.write(f"**{r['Estado']}**  ·  {r['Serviço']}  /  {r['Verificação']}  ·  Backup: {ATIVOS[ativo][2]}  ·  SMART: {dados[-1]['SMART'] or 'sem sensor'}")
st.write(f"Espaço livre {r['Livre']}  ·  Regra ≤ {limite}% por {janela} leituras  ·  {r['Sequência']} leituras seguidas no limite ou abaixo.")
st.info({'Crítico':'Priorize a capacidade do volume e confira o backup antes de qualquer limpeza.',
         'Atenção':'Confira o crescimento do volume e programe expansão.',
         'Saudável':'Confira a nova leitura às 09:16 UTC.',
         'Sem dados':'Coleta vencida. Confira o agente e o enlace. O gráfico termina na última amostra válida.'}[r['Estado']])
df = pd.DataFrame(dados).set_index('minuto')
st.line_chart(df[['CPU','RAM','livre','temperatura']].dropna(axis=1,how='all'),
              x_label='Minutos após 09:00 UTC',y_label='Uso e espaço livre (%) / temperatura (°C)')
st.caption('SMART é uma leitura de estado do disco, quando disponível. CPU, RAM e temperatura são contextuais.')
st.subheader('Histórico • regra selecionada')
for t, msg in eventos[ativo]:
    st.write(f'09:{t:02} UTC   /   {msg}')
if not eventos[ativo]:
    st.write('Nenhum alerta de disco registrado.')
st.download_button('Exportar leituras CSV',df.to_csv(),ativo+'.csv','text/csv')
