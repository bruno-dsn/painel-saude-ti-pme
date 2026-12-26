import streamlit as st
import pandas as pd
from saude import ATIVOS, CENARIOS, avaliar, serie

st.set_page_config(page_title="Pulso • Operações", layout="wide")
st.markdown("""<style>
.block-container{max-width:1190px;padding:3.2rem 2.8rem 3.3rem}
[data-testid=stHeader]{background:#fff}
[data-testid=stMetric]{border:1px solid #dce3ee;background:#f6f8fc;border-radius:6px;padding:12px 18px}
[data-testid=stMetricValue]{color:#204abc;letter-spacing:-.035em}
[data-testid=stCaptionContainer]{color:#535e72}
[data-testid=stMain] h1{color:white;background:url(data:image/svg+xml;base64,PHN2ZyB2aWV3Qm94PSIwIDAgNDYwIDI3MCIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj48ZGVmcz48bGluZWFyR3JhZGllbnQgaWQ9ImciIHgyPSIwLjgiIHkyPSIxIj48c3RvcCBzdG9wLWNvbG9yPSIjZDVlNmZmIi8+PHN0b3Agb2Zmc2V0PSIuMzUiIHN0b3AtY29sb3I9IiM3NmJhZmYiLz48c3RvcCBvZmZzZXQ9Ii43IiBzdG9wLWNvbG9yPSIjNDc3OWZmIi8+PHN0b3Agb2Zmc2V0PSIxIiBzdG9wLWNvbG9yPSIjZDJmNGZmIi8+PC9saW5lYXJHcmFkaWVudD48L2RlZnM+PGcgZmlsbD0ibm9uZSIgc3Ryb2tlPSJ1cmwoI2cpIiBzdHJva2Utd2lkdGg9IjEuMTUiPjxlbGxpcHNlIHJ4PSIxMjcuMCIgcnk9IjQ0LjAiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDE5NC4wIDExMC4wKSByb3RhdGUoMTMuMCkiIG9wYWNpdHk9IjAuNTMiLz48ZWxsaXBzZSByeD0iMTI3LjAiIHJ5PSI0NS43IiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgxOTYuOCAxMTEuNSkgcm90YXRlKDE1LjApIiBvcGFjaXR5PSIwLjU0Ii8+PGVsbGlwc2Ugcng9IjEyNy4wIiByeT0iNDcuNCIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMTk5LjUgMTEzLjEpIHJvdGF0ZSgxNy4xKSIgb3BhY2l0eT0iMC41NSIvPjxlbGxpcHNlIHJ4PSIxMjcuMCIgcnk9IjQ5LjAiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDIwMi4zIDExNC42KSByb3RhdGUoMTkuMSkiIG9wYWNpdHk9IjAuNTYiLz48ZWxsaXBzZSByeD0iMTI3LjAiIHJ5PSI1MC43IiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgyMDUuMSAxMTYuMSkgcm90YXRlKDIxLjEpIiBvcGFjaXR5PSIwLjU3Ii8+PGVsbGlwc2Ugcng9IjEyNy4wIiByeT0iNTIuNCIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMjA3LjggMTE3LjYpIHJvdGF0ZSgyMy4xKSIgb3BhY2l0eT0iMC41OCIvPjxlbGxpcHNlIHJ4PSIxMjcuMCIgcnk9IjU0LjEiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDIxMC42IDExOS4yKSByb3RhdGUoMjUuMikiIG9wYWNpdHk9IjAuNTkiLz48ZWxsaXBzZSByeD0iMTI3LjAiIHJ5PSI1NS43IiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgyMTMuNCAxMjAuNykgcm90YXRlKDI3LjIpIiBvcGFjaXR5PSIwLjYwIi8+PGVsbGlwc2Ugcng9IjEyNy4wIiByeT0iNTcuNCIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMjE2LjEgMTIyLjIpIHJvdGF0ZSgyOS4yKSIgb3BhY2l0eT0iMC42MSIvPjxlbGxpcHNlIHJ4PSIxMjcuMCIgcnk9IjU5LjEiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDIxOC45IDEyMy44KSByb3RhdGUoMzEuMykiIG9wYWNpdHk9IjAuNjMiLz48ZWxsaXBzZSByeD0iMTI3LjAiIHJ5PSI2MC44IiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgyMjEuNiAxMjUuMykgcm90YXRlKDMzLjMpIiBvcGFjaXR5PSIwLjY0Ii8+PGVsbGlwc2Ugcng9IjEyNy4wIiByeT0iNjIuNCIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMjI0LjQgMTI2LjgpIHJvdGF0ZSgzNS4zKSIgb3BhY2l0eT0iMC42NSIvPjxlbGxpcHNlIHJ4PSIxMjcuMCIgcnk9IjY0LjEiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDIyNy4yIDEyOC40KSByb3RhdGUoMzcuNCkiIG9wYWNpdHk9IjAuNjYiLz48ZWxsaXBzZSByeD0iMTI3LjAiIHJ5PSI2NS44IiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgyMjkuOSAxMjkuOSkgcm90YXRlKDM5LjQpIiBvcGFjaXR5PSIwLjY3Ii8+PGVsbGlwc2Ugcng9IjEyNy4wIiByeT0iNjcuNSIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMjMyLjcgMTMxLjQpIHJvdGF0ZSg0MS40KSIgb3BhY2l0eT0iMC42OCIvPjxlbGxpcHNlIHJ4PSIxMjcuMCIgcnk9IjY5LjEiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDIzNS41IDEzMi45KSByb3RhdGUoNDMuNCkiIG9wYWNpdHk9IjAuNjkiLz48ZWxsaXBzZSByeD0iMTI3LjAiIHJ5PSI3MC44IiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgyMzguMiAxMzQuNSkgcm90YXRlKDQ1LjUpIiBvcGFjaXR5PSIwLjcwIi8+PGVsbGlwc2Ugcng9IjEyNy4wIiByeT0iNzIuNSIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMjQxLjAgMTM2LjApIHJvdGF0ZSg0Ny41KSIgb3BhY2l0eT0iMC43MSIvPjxlbGxpcHNlIHJ4PSIxMjcuMCIgcnk9Ijc0LjIiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDI0My44IDEzNy41KSByb3RhdGUoNDkuNSkiIG9wYWNpdHk9IjAuNzIiLz48ZWxsaXBzZSByeD0iMTI3LjAiIHJ5PSI3NS45IiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgyNDYuNSAxMzkuMSkgcm90YXRlKDUxLjYpIiBvcGFjaXR5PSIwLjczIi8+PGVsbGlwc2Ugcng9IjEyNy4wIiByeT0iNzcuNSIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMjQ5LjMgMTQwLjYpIHJvdGF0ZSg1My42KSIgb3BhY2l0eT0iMC43NCIvPjxlbGxpcHNlIHJ4PSIxMjcuMCIgcnk9Ijc5LjIiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDI1Mi4xIDE0Mi4xKSByb3RhdGUoNTUuNikiIG9wYWNpdHk9IjAuNzUiLz48ZWxsaXBzZSByeD0iMTI3LjAiIHJ5PSI4MC45IiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgyNTQuOCAxNDMuNikgcm90YXRlKDU3LjYpIiBvcGFjaXR5PSIwLjc2Ii8+PGVsbGlwc2Ugcng9IjEyNy4wIiByeT0iODIuNiIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMjU3LjYgMTQ1LjIpIHJvdGF0ZSg1OS43KSIgb3BhY2l0eT0iMC43NyIvPjxlbGxpcHNlIHJ4PSIxMjcuMCIgcnk9Ijg0LjIiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDI2MC40IDE0Ni43KSByb3RhdGUoNjEuNykiIG9wYWNpdHk9IjAuNzgiLz48ZWxsaXBzZSByeD0iMTI3LjAiIHJ5PSI4NS45IiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgyNjMuMSAxNDguMikgcm90YXRlKDYzLjcpIiBvcGFjaXR5PSIwLjc5Ii8+PGVsbGlwc2Ugcng9IjEyNy4wIiByeT0iODcuNiIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMjY1LjkgMTQ5LjgpIHJvdGF0ZSg2NS44KSIgb3BhY2l0eT0iMC44MSIvPjxlbGxpcHNlIHJ4PSIxMjcuMCIgcnk9Ijg5LjMiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDI2OC42IDE1MS4zKSByb3RhdGUoNjcuOCkiIG9wYWNpdHk9IjAuODIiLz48ZWxsaXBzZSByeD0iMTI3LjAiIHJ5PSI5MC45IiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgyNzEuNCAxNTIuOCkgcm90YXRlKDY5LjgpIiBvcGFjaXR5PSIwLjgzIi8+PGVsbGlwc2Ugcng9IjEyNy4wIiByeT0iOTIuNiIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMjc0LjIgMTU0LjQpIHJvdGF0ZSg3MS45KSIgb3BhY2l0eT0iMC44NCIvPjxlbGxpcHNlIHJ4PSIxMjcuMCIgcnk9Ijk0LjMiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDI3Ni45IDE1NS45KSByb3RhdGUoNzMuOSkiIG9wYWNpdHk9IjAuODUiLz48ZWxsaXBzZSByeD0iMTI3LjAiIHJ5PSI5Ni4wIiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgyNzkuNyAxNTcuNCkgcm90YXRlKDc1LjkpIiBvcGFjaXR5PSIwLjg2Ii8+PGVsbGlwc2Ugcng9IjEyNy4wIiByeT0iOTcuNiIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMjgyLjUgMTU4LjkpIHJvdGF0ZSg3Ny45KSIgb3BhY2l0eT0iMC44NyIvPjxlbGxpcHNlIHJ4PSIxMjcuMCIgcnk9Ijk5LjMiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDI4NS4yIDE2MC41KSByb3RhdGUoODAuMCkiIG9wYWNpdHk9IjAuODgiLz48ZWxsaXBzZSByeD0iMTI3LjAiIHJ5PSIxMDEuMCIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMjg4LjAgMTYyLjApIHJvdGF0ZSg4Mi4wKSIgb3BhY2l0eT0iMC44OSIvPjwvZz48L3N2Zz4=) right -3% center / auto 124% no-repeat,radial-gradient(ellipse at 84% 110%,#204eb8,transparent 47%),linear-gradient(116deg,#101217,#141e30 60%,#112955);padding:32px 32% 38px 38px;font-size:clamp(34px,3.7vw,48px);letter-spacing:-.045em;line-height:1.07;border-radius:6px;text-wrap:balance}
[data-testid=stMain] h1:before{content:"MONITORAMENTO    /    SIMULAÇÃO 09:15 UTC";color:#d0e2ff;display:block;font:600 12px Arial;letter-spacing:.17em;margin-bottom:19px}
h2,h3{letter-spacing:-.03em}
[data-testid=stDownloadButton] button{background:#345ee5;color:white;border-color:#345ee5}
@media(max-width:850px){.block-container{padding:3.7rem 1rem 2rem}[data-testid=stMain] h1{font-size:30px;padding:24px 18px;background:linear-gradient(110deg,#0c1422,#224c9c)}}
</style>""", unsafe_allow_html=True)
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
