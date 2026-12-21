# Pulso • Saúde de TI para pequenas empresas

O portal responde, mas o servidor está com 5% de espaço livre. O painel separa disponibilidade do serviço, capacidade do equipamento e confiança na coleta. Essa distinção evita declarar um ativo saudável só porque o último valor conhecido era bom.

![Painel com quatro serviços disponíveis e um alerta crítico de disco](Saude.png)

## Três testes em dois minutos

| Cenário | O que conferir | Próximo passo |
| --- | --- | --- |
| Operação normal | Uma leitura de 8% às 09:01 não abre alerta com janela 3 | Confirme a recuperação na leitura seguinte |
| Disco baixo persistente | Em SRV-01, alerta às 09:06, recuperação às 09:07 e nova abertura às 09:13 | Aumente a janela para 6. As últimas cinco leituras deixam de bastar |
| Coleta indisponível | AP-02 parou às 09:04. Às 09:15 há três verificações válidas e uma desconhecida | Selecione AP-02. Confira o último ponto no gráfico e exporte o CSV |

```mermaid
flowchart TD
 A[Inventário] --> B{Coleta válida?}
 B -->|Não| C[Sem dados]
 B -->|Sim| D{Disco no limite pela janela?}
 D -->|Não| E[Saudável nas regras avaliadas]
 D -->|Sim| F{Até metade do limite?}
 F -->|Sim| G[Crítico]
 F -->|Não| H[Atenção]
```

## Por que exigir persistência?

A cada minuto o modelo compara espaço livre com o limite inclusivo de 15%. Três amostras consecutivas abrangem dois minutos entre a primeira e a terceira leitura. Uma leitura acima encerra o alerta. Alterar os controles recalcula o histórico inteiro, sem gravar mudanças permanentes.

CPU, RAM, temperatura e SMART ajudam na investigação. Os alertas implementados tratam de espaço e validade da coleta. Equipamentos de rede não fornecem disco neste conjunto. Backup e serviço são registros de exemplo, sem sondas reais. Os quatro testes locais incluem limite exato, dados ausentes, validade e cenários de interface.

## Executar e conferir

Com Python 3.12 na pasta do projeto, use um ambiente virtual e execute os comandos abaixo.

```bash
python -m pip install -r requirements.txt
python -m unittest
python -m streamlit run app.py
```

Para publicar, conecte o repositório no [Streamlit Community Cloud](https://share.streamlit.io/), escolha a branch `main`, arquivo `app.py` e Python 3.12. Teste os controles e o download em uma sessão nova. Não é preciso configurar segredos. As telas usam a empresa fictícia Aurora e não acessam sistemas reais.
