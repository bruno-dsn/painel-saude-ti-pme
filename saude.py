"""Uma amostra por minuto. A referência fixa torna o replay reproduzível."""
ATIVOS = {
    'SRV-01': ('Servidor', 'Portal', 'OK às 02h'),
    'PC-07': ('Estação', 'Cliente web', 'OK às 03h'),
    'SW-01': ('Switch', 'Rede local', 'Configuração salva'),
    'AP-02': ('Wi-Fi', 'Visitantes', 'Não informado'),
}
CENARIOS = ['Operação normal', 'Disco baixo persistente', 'Coleta indisponível']


def serie(ativo, caso):
    rede = ativo in ('SW-01', 'AP-02')
    baixo = caso == CENARIOS[1] and ativo == 'SRV-01'
    fim = 5 if caso == CENARIOS[2] and ativo == 'AP-02' else 16
    livres = [34, 8, 31, 29, 12, 11, 10, 30, 28, 27, 26, 9, 8, 7, 6, 5]
    return [dict(minuto=i, CPU=20+(i*13+len(ativo))%40, RAM=44+i,
                 livre=None if rede else (livres[i] if baixo else 8 if i==1 else 49-i),
                 temperatura=39+i%6 if ativo!='AP-02' else None,
                 SMART=None if rede else 'OK') for i in range(fim)]


def avaliar(dados, limite=15, janela=3, validade=3, disco=True):
    historico, n, anterior = [], 0, None
    for x in dados:
        if anterior is not None and x['minuto'] != anterior+1:
            n = 0
        anterior = x['minuto']
        if x['livre'] is None:
            if n >= janela:
                historico.append((anterior, 'Interrompido • leitura ausente'))
            n = 0
        elif x['livre'] <= limite:
            n += 1
            if n == janela:
                historico.append((anterior, 'Alerta aberto'))
        else:
            if n >= janela:
                historico.append((anterior, 'Recuperado'))
            n = 0
    if not dados or 15-anterior > validade or (disco and dados[-1]['livre'] is None):
        return 'Sem dados', n, historico
    if n >= janela:
        return ('Crítico' if dados[-1]['livre'] <= limite/2 else 'Atenção'), n, historico
    return 'Saudável', n, historico
