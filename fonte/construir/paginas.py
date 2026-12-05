"""Páginas escritas à mão: início, guia do docente, README, LICENCA e metadados. Os dados vêm de dados/."""
import json

TITULO_LONGO = "Realidade aumentada na Web com MindAR: do cartaz impresso ao smartphone, sem instalar nada"


def _tabela(rotulo, cab, linhas, primeira_cab=True):
    out = ['<div class="rolavel" role="group" aria-label="Tabela: %s" tabindex="0"><table>' % rotulo]
    if cab:
        out.append("<thead><tr>%s</tr></thead>" % "".join('<th scope="col">%s</th>' % c for c in cab))
    out.append("<tbody>")
    for l in linhas:
        if primeira_cab:
            out.append('<tr><th scope="row">%s</th>%s</tr>' % (l[0], "".join("<td>%s</td>" % c for c in l[1:])))
        else:
            out.append("<tr>%s</tr>" % "".join("<td>%s</td>" % c for c in l))
    out.append("</tbody></table></div>")
    return "".join(out)


def _apa(curso):
    nomes = [("%s, %s" % (a["apelido"], a["iniciais"])) for a in curso["autores"]]
    autores = ", ".join(nomes[:-1]) + ", &amp; " + nomes[-1]
    doi = ' <a href="https://doi.org/%s">https://doi.org/%s</a>' % (curso["doi"], curso["doi"]) if curso.get("doi") else ""
    return "%s (%s). <i>%s</i> (Versão %s) [Recurso educativo aberto]. Zenodo.%s" % (autores, curso["ano"], TITULO_LONGO, curso["versao"], doi)


def _json_ld(curso):
    autores = []
    for a in curso["autores"]:
        p = {"@type": "Person", "name": a["nome"]}
        if a.get("orcid"):
            p["identifier"] = "https://orcid.org/" + a["orcid"]
        autores.append(p)
    dados = {
        "@context": "https://schema.org", "@type": "Course", "name": TITULO_LONGO, "description": curso["descricao"],
        "inLanguage": "pt-PT", "author": autores, "identifier": "https://doi.org/" + curso["doi"], "url": curso["site"], "license": "https://creativecommons.org/licenses/by-sa/4.0/",
        "isAccessibleForFree": True, "version": curso["versao"], "educationalLevel": "Ensino superior",
        "learningResourceType": ["módulo de aprendizagem", "exemplo de código", "autoavaliação", "guia do docente"],
        "keywords": ["recursos educativos abertos", "realidade aumentada", "WebXR", "WebAR", "MindAR", "A-Frame", "glTF", "privacidade", "acessibilidade"],
        "hasPart": [{"@type": "LearningResource", "name": "Módulo %s: %s" % (m["num"], m["titulo"]), "timeRequired": m["duracao"]} for m in curso["modulos"]],
    }
    return '<script type="application/ld+json">\n%s\n</script>\n' % json.dumps(dados, ensure_ascii=False, indent=1)


EXEMPLOS = [
    ("exemplos/exemplo-1-caixa.html", "Exemplo 1 · Módulo 2", "Uma caixa sobre o cartaz", "A cena mínima: alvo, câmara e uma caixa presa ao cartaz."),
    ("exemplos/exemplo-2-modelo.html", "Exemplo 2 · Módulo 3", "Um modelo 3D que roda", "Um pavilhão em glTF, de pé sobre o cartaz, a rodar devagar."),
    ("exemplos/exemplo-3-interacao.html", "Exemplo 3 · Módulo 3", "Tocar e ouvir", "Toque no modelo, animação de resposta, som e avisos acessíveis."),
    ("exemplos/exemplo-4-entrada.html", "Exemplo 4 · Módulo 4", "Entrada e consentimento", "Página de entrada, câmara só depois do clique, erros e medição do tempo."),
    ("exemplos/ferramentas/compilar-alvo.html", "Ferramenta · Módulo 2", "Compilar um alvo", "Transforma uma imagem num ficheiro .mind, sem a enviar para nenhum servidor."),
    ("exemplos/alvo/cartaz.png", "Para imprimir", "O cartaz dos exemplos", "Imprima em A4 ou abra noutro ecrã. É o alvo dos quatro exemplos."),
]


def inicio(g, numeros):
    curso, e = g.curso, g.e
    out = [g.cabeca(TITULO_LONGO, curso["descricao"], _json_ld(curso)), "<body>\n"]
    out.append(g.barra("Recurso educativo aberto", '<a class="botao pequeno" href="glossario.html">Glossário</a><a class="botao pequeno" href="guia-docente.html">Guia do docente</a>'))
    total_h = sum(n["tempo"] for n in numeros.values()) / 60
    out.append(
        '<header class="capa"><div class="conteudo"><p class="sobre">Recurso educativo aberto · Realidade expandida na Web</p>'
        '<h1>%s</h1><p class="sub">%s</p>'
        '<ul class="ficha"><li>Ensino superior: multimédia, design, comunicação, educação, património</li><li>Cerca de %d horas, em quatro módulos</li>'
        '<li>Estudo autónomo, b-learning ou sala</li><li>CC BY-SA 4.0 · código MIT</li></ul></div></header>\n<main id="conteudo">\n'
        % (e(curso["titulo"]), e(curso["descricao"]), round(total_h)))
    out.append(
        '<section class="bloco" aria-labelledby="t-oque"><div class="conteudo"><h2 id="t-oque">O que é</h2>'
        '<p class="lead">Uma experiência de realidade aumentada não precisa de uma aplicação. Basta um cartaz, um endereço e o navegador do smartphone. '
        'Este recurso ensina a fazê-lo com duas bibliotecas abertas, o A-Frame e o MindAR, e a fazê-lo bem: rápido, sem enviar imagens da câmara a ninguém, '
        'com alternativas para quem não pode usar a câmara e com os direitos de autor em ordem.</p>'
        '<p class="estreito">Os quatro módulos vão dos conceitos ao projeto. Cada um tem passos curtos, pontos de verificação com a resposta escondida, '
        'exemplos que funcionam sem internet e uma autoavaliação comentada.</p>'
        '<h3>Como funciona cada módulo</h3><ul class="grelha">'
        '<li class="cartao"><h4>Passos curtos</h4><p>Uma ideia ou uma tarefa de cada vez, com tempo indicativo.</p></li>'
        '<li class="cartao"><h4>Código explicado</h4><p>Os exemplos aparecem completos, com números de linha, e são explicados parte a parte. Pode copiá-los com um botão.</p></li>'
        '<li class="cartao cartao-cp"><h4>Pontos de verificação</h4><p>Perguntas para responder antes de abrir a resposta, e tarefas marcadas como checkpoint.</p></li>'
        '<li class="cartao"><h4>Passo a passo</h4><p>O botão “Passo a passo” mostra um passo de cada vez; avança com as setas do teclado.</p></li>'
        '<li class="cartao"><h4>Andamento guardado</h4><p>Marque os passos feitos. Fica guardado neste navegador.</p></li>'
        '<li class="cartao"><h4>Autoavaliação</h4><p>Seis perguntas por módulo, com resposta comentada.</p></li>'
        '</ul></div></section>\n')
    out.append('<section class="bloco" aria-labelledby="t-mod"><div class="conteudo"><h2 id="t-mod">Os quatro módulos</h2>'
               '<p class="estreito">Fazem-se por ordem: cada módulo prático parte do resultado do anterior.</p><div class="grelha">')
    for m in curso["modulos"]:
        n = numeros[m["id"]]
        etiquetas = "".join('<span class="etiqueta">%s</span>' % e(x) for x in m["precisa"])
        out.append('<a class="cartao modulo" href="%s" data-aula="%s" data-total="%d"><span class="num">Módulo %s · %s · %s</span><h3>%s</h3>'
                   '<p>%s</p><p class="andamento" role="status">Por começar</p><span class="etiquetas">%s</span></a>'
                   % (m["ficheiro"], m["id"], n["total"], m["num"], e(m["tipo"]), e(m["duracao"]), e(m["titulo"]), e(m["resumo"]), etiquetas))
    out.append('</div></div></section>\n')
    out.append('<section class="bloco" id="exemplos" aria-labelledby="t-ex"><div class="conteudo"><h2 id="t-ex">Os exemplos</h2>'
               '<p class="estreito">Os exemplos estão na pasta <code>exemplos/</code>, com as bibliotecas, o alvo, o modelo e o som. Não fazem pedidos a outros servidores. '
               '<strong>Abra-os através de um servidor</strong> (<code>http://localhost</code> no computador ou HTTPS no smartphone), '
               'como se explica no Módulo 2. Com duplo clique no ficheiro, o navegador bloqueia o carregamento do alvo e a experiência não arranca.</p><ul class="exemplos">')
    for href, rot, tit, txt in EXEMPLOS:
        out.append('<li class="cartao"><p class="rotulo">%s</p><h3><a href="%s" target="_blank" rel="noopener">%s</a></h3><p>%s</p></li>' % (rot, href, tit, txt))
    out.append('</ul></div></section>\n')
    out.append('<section class="bloco" aria-labelledby="t-precisa"><div class="conteudo"><h2 id="t-precisa">O que precisa</h2>')
    out.append(_tabela("O que precisa", ["O quê", "Versão usada", "Para quê"], [
        ["Navegador", "Chrome, Edge, Firefox ou Safari recentes", "Ler o recurso e correr os exemplos"],
        ["A-Frame", "1.8.0 (incluído em exemplos/vendor)", "Descrever a cena em HTML"],
        ["MindAR", "1.2.5 (incluído em exemplos/vendor)", "Rastreio de imagem e compilação de alvos"],
        ["Servidor local", "Python 3 (<code>python -m http.server</code>) ou a extensão Live Server do VS Code", "Testar no computador"],
        ["Alojamento com HTTPS", "GitHub Pages, Netlify ou o servidor da instituição", "Testar no smartphone e publicar"],
        ["Smartphone", "Android com Chrome ou iPhone com Safari", "Módulos 1 a 4"],
        ["Node.js (opcional)", "18 ou mais recente", "Otimizar modelos com o glTF Transform (Módulo 3)"],
    ]))
    out.append('</div></section>\n')
    out.append('<section class="bloco" aria-labelledby="t-ver"><div class="conteudo"><h2 id="t-ver">O que foi verificado</h2>'
               '<p class="estreito">Os quatro exemplos e a ferramenta de compilação foram testados de forma automática no Chrome para Linux, com uma câmara simulada '
               '(uma fotografia do cartaz em perspetiva, em vez do vídeo de uma câmara real): em todos, o alvo foi encontrado e, nos Exemplos 3 e 4, o toque fez tocar o som. '
               'Nenhum exemplo fez pedidos a outros servidores. A ferramenta de compilação produziu um ficheiro <code>.mind</code> idêntico ao incluído.</p>'
               '<p class="estreito"><strong>Ainda não foram testados em smartphones reais.</strong> Antes de usar o recurso com uma turma, abra os exemplos publicados por HTTPS '
               'num Android e num iPhone. O guia do docente tem uma lista de verificação.</p>'
               '<p class="estreito">As páginas do recurso foram verificadas com o axe-core (acessibilidade) e com o validador de HTML do W3C, e lidas num ecrã de 390 píxeis de largura.</p>'
               '</div></section>\n')
    autores = "; ".join("%s%s" % (e(a["nome"]), " (ORCID %s)" % a["orcid"] if a.get("orcid") else "") for a in curso["autores"])
    out.append('<section class="bloco" id="sobre" aria-labelledby="t-sobre"><div class="conteudo"><h2 id="t-sobre">Sobre este recurso</h2><h3>Ficha de planificação</h3>')
    out.append(_tabela("Ficha de planificação", None, [
        ["Título do REA", "<i>%s</i>" % TITULO_LONGO],
        ["Autores", autores],
        ["Público-alvo", "Estudantes do ensino superior e docentes de multimédia, design, comunicação, educação e património. O Módulo 1 não exige experiência de programação; os restantes pedem noções de HTML"],
        ["Objetivos de aprendizagem", "Distinguir realidade aumentada, virtual e mista e aplicar os critérios de Azuma · criar e publicar uma experiência de realidade aumentada na Web a partir de uma imagem-alvo · integrar modelos 3D com animação, toque e som · avaliar a experiência quanto ao desempenho, à privacidade, à acessibilidade e aos direitos de autor · justificar o que a experiência ganha por estar ancorada ao objeto físico"],
        ["Formatos", "Texto, esquemas e capturas de ecrã; código comentado e copiável; exemplos interativos de realidade aumentada; modelo 3D (glTF) e som; perguntas de autoavaliação. Sítio web autónomo (HTML, CSS e JavaScript), que funciona sem internet, e pacote SCORM 1.2"],
        ["Licença", 'Conteúdos: <a href="https://creativecommons.org/licenses/by-sa/4.0/deed.pt">CC BY-SA 4.0</a>; código: MIT'],
        ["Ferramentas utilizadas", "A-Frame 1.8.0 e MindAR 1.2.5 (experiências); glTF Transform (modelo 3D); Python (geração do sítio e do cartaz); Playwright, axe-core e validador do W3C (testes); GitHub Pages, Zenodo e Notion (publicação)"],
        ["Estratégia de avaliação", "Pontos de verificação com resposta comentada em cada secção; seis perguntas de autoavaliação por módulo; desafios práticos nos Módulos 2 e 3; projeto final com rubrica de quatro níveis, no guia do docente"],
        ["Repositório de publicação", 'Zenodo: <a href="https://doi.org/%s">https://doi.org/%s</a> (todas as versões) · em linha: <a href="%s">%s</a> · código: <a href="%s">GitHub</a>' % (curso["doi"], curso["doi"], curso["site"], curso["site"], curso["repositorio"])],
        ["Versão e língua", "%s (%s) · português (Portugal)" % (curso["versao"], curso["ano"])],
        ["Origem", e(curso["origem"])],
    ]))
    out.append('<h3>Critérios de qualidade</h3><p class="estreito">Como o recurso responde aos sete critérios de qualidade para REA trabalhados na unidade curricular <i>Recursos Educativos Digitais</i>. É uma autoavaliação dos autores, não uma revisão independente.</p>')
    out.append(_tabela("Critérios de qualidade", ["Critério", "Como o recurso responde"], [
        ["Clareza e rigor conceptual", "Conceitos apoiados em fontes académicas indicadas; afirmações técnicas confirmadas em testes; estado de compatibilidade dos navegadores datado."],
        ["Acessibilidade e usabilidade", "Navegação por teclado, texto alternativo nas imagens e estados anunciados a leitores de ecrã; páginas verificadas com o axe-core; funciona no computador e no smartphone, sem instalação nem conta."],
        ["Interatividade e envolvimento", "Exemplos de realidade aumentada que o estudante experimenta e altera; pontos de verificação; autoavaliação com retorno imediato; desafios sobre imagens e modelos seus."],
        ["Alinhamento com os objetivos pedagógicos", "Cada módulo abre com os objetivos e fecha com uma evidência; a correspondência está no guia do docente."],
        ["Licenciamento claro e aberto", "CC BY-SA 4.0 nos conteúdos e MIT no código, indicadas em todas as páginas; os avisos de licença das bibliotecas vão incluídos."],
        ["Adaptação e reutilização", "Formatos abertos (HTML, glTF, JSON); textos e programas de geração incluídos na pasta <code>fonte/</code>; exemplos autónomos; repositório público."],
        ["Inclusão e diversidade de formatos", "Texto, esquemas, capturas, código, experiências interativas, som e 3D; alternativa em texto para quem não pode usar a câmara. Ainda não tem vídeo nem narração áudio."],
    ]))
    out.append(
        '<h3>Licenças</h3><p class="estreito">Os textos, os esquemas, o cartaz, o modelo 3D e o som têm a licença '
        '<a href="https://creativecommons.org/licenses/by-sa/4.0/deed.pt">Creative Commons Atribuição-CompartilhaIgual 4.0 (CC BY-SA 4.0)</a>. '
        'O código dos exemplos e destas páginas tem a licença MIT. O A-Frame e o MindAR têm a licença MIT; os avisos de licença vão em <code>exemplos/vendor/</code>. '
        'Os tipos de letra Space Grotesk e JetBrains Mono têm a licença SIL Open Font License 1.1.</p>'
        '<h3>Como citar</h3><p class="estreito" id="comoCitar">%s</p>'
        '<h3>Créditos</h3><p class="estreito" id="creditos">O recurso adapta, para estudo autónomo, a microcredencial concebida pelos autores. '
        'Os textos, o código dos exemplos e os testes automáticos foram preparados com o apoio de um assistente de inteligência artificial (Claude, da Anthropic), '
        'a partir dos documentos da microcredencial e das indicações dos autores, que reviram o resultado.</p>'
        '</div></section>\n</main>\n' % _apa(curso))
    out.append(g.rodape())
    return "".join(out)


def guia(g, numeros):
    curso, e = g.curso, g.e
    out = [g.cabeca("Guia do docente · " + curso["titulo"], "Guia do docente do recurso educativo aberto " + curso["titulo"] + "."), "<body>\n"]
    out.append(g.barra("Guia do docente"))
    out.append('<header class="capa"><div class="conteudo"><p class="sobre">%s</p><h1>Guia do docente</h1>'
               '<p class="sub">Como usar o recurso numa unidade curricular, numa microcredencial ou numa oficina, e como avaliar o projeto final.</p></div></header>\n'
               '<main id="conteudo">' % e(curso["titulo"]))

    def sec(n, titulo):
        return '<section class="bloco" aria-labelledby="g%d"><div class="conteudo"><h2 id="g%d">%d. %s</h2>' % (n, n, n, titulo)

    total = sum(n["tempo"] for n in numeros.values())
    out.append(sec(1, "O recurso em resumo"))
    out.append(_tabela("O recurso em resumo", ["Módulo", "Tipo", "Passos", "Pontos de controlo", "Tempo"],
                       [["%s · %s" % (m["num"], e(m["titulo"])), e(m["tipo"]), str(numeros[m["id"]]["total"]), str(numeros[m["id"]]["checkpoints"]), g.minutos(numeros[m["id"]]["tempo"])]
                        for m in curso["modulos"]] + [["Total", "", str(sum(n["total"] for n in numeros.values())), str(sum(n["checkpoints"] for n in numeros.values())), g.minutos(total)]]))
    out.append('<p class="estreito">O tempo indicado é o de estudo e prática guiada, somado a partir dos passos. O projeto final, os testes em vários dispositivos '
               'e as leituras complementares acrescentam tempo, que depende da ambição de cada projeto.</p></div></section>\n')

    out.append(sec(2, "Objetivos e evidências"))
    out.append(_tabela("Objetivos e evidências", ["Módulo", "O estudante é capaz de…", "Evidência"], [
        ["1", "distinguir RA, RV, RM e XR; aplicar os critérios de Azuma; explicar os modos da Web imersiva, o contexto seguro e o processamento local", "Matriz de três casos (Exercício 1) e diagnóstico do navegador (Exercício 2)"],
        ["2", "escolher e compilar um alvo; explicar uma cena mínima; testar com servidor local; publicar por HTTPS", "Endereço público do desafio “O seu próprio alvo”"],
        ["3", "preparar e otimizar um modelo glTF; acertar escala e orientação; animar; tornar tocável; dar avisos acessíveis", "Desafio “O seu modelo no seu alvo”, com o tempo até à RA medido"],
        ["4", "criar uma entrada com consentimento; medir desempenho; verificar pedidos a terceiros; rever acessibilidade; documentar licenças e IA; justificar a ancoragem", "Projeto final (endereço, alvo, pasta, relatório, vídeo)"],
    ], primeira_cab=True))
    out.append('</div></section>\n')

    out.append(sec(3, "Três formas de usar"))
    out.append('<ul class="grelha">'
               '<li class="cartao"><h3>Autónomo</h3><p>O estudante segue os módulos por ordem, ao seu ritmo. As respostas dos pontos de verificação e a autoavaliação dão retorno imediato. '
               'Recomenda-se um canal para dúvidas (fórum ou correio) e uma data para o projeto final.</p></li>'
               '<li class="cartao cartao-a"><h3>B-learning ou microcredencial</h3><p>Uma atividade formativa por módulo, de duas a três semanas cada. '
               'Módulo 1: fórum com a matriz de casos. Módulo 2: entrega do endereço. Módulo 3: entrega do desafio com medições. Módulo 4: projeto final com rubrica. '
               'Uma sessão síncrona no início do Módulo 2 resolve a maior parte dos problemas de servidor e de HTTPS.</p></li>'
               '<li class="cartao cartao-b"><h3>Sala de aula</h3><p>Módulo 1 numa aula teórico-prática de 3 horas, com os exercícios em pares. Módulos 2 e 3 em laboratório (duas sessões de 3 a 4 horas cada), '
               'com o docente a publicar os exemplos num endereço HTTPS da instituição para os estudantes testarem no smartphone desde o início. Módulo 4 como projeto, com apresentação.</p></li>'
               '</ul></div></section>\n')

    out.append(sec(4, "Pistas para a discussão"))
    out.append('<ul class="estreito">'
               '<li><strong>Módulo 1.</strong> Um filtro de selfie é realidade aumentada? E um vídeo 360°? Que caso da matriz foi mais difícil de classificar, e porquê?</li>'
               '<li><strong>Módulo 1.</strong> Se uma plataforma fechada encerrar, o que acontece às experiências criadas nela? O que muda com normas abertas?</li>'
               '<li><strong>Módulo 2.</strong> Que imagens do vosso contexto (manuais, cartazes, embalagens, obras) dariam bons alvos? Quais dariam maus alvos, e o que fariam para os melhorar?</li>'
               '<li><strong>Módulo 3.</strong> Que modelo escolheram, de onde veio e que licença tem? Quanto pesava antes e depois de otimizado?</li>'
               '<li><strong>Módulo 4.</strong> O que ganha a vossa experiência por estar ancorada? Conseguem imaginar a mesma ideia sem RA? Seria pior, e em quê?</li>'
               '<li><strong>Módulo 4.</strong> A página diz que as imagens não saem do smartphone. Como o provaram?</li>'
               '</ul></div></section>\n')

    out.append(sec(5, "Rubrica do projeto final"))
    out.append(_tabela("Rubrica do projeto final", ["Critério (peso)", "Insuficiente", "Suficiente", "Bom", "Muito bom"], [
        ["Funcionamento (25 %)", "Não abre ou não reconhece o alvo", "Reconhece o alvo; registo instável ou interação falha às vezes", "Reconhecimento e registo estáveis; interação funciona", "Reconhece depressa, registo estável, interação sempre responsiva, em Android e iOS"],
        ["Pertinência da ancoragem (25 %)", "O objeto serve só de interruptor", "Há relação com o objeto, pouco explorada", "O conteúdo relaciona-se com pontos precisos do objeto", "A experiência só faz sentido sobre aquele objeto e a reflexão argumenta-o com base nos conceitos do Módulo 1"],
        ["Desempenho e publicação (15 %)", "Sem HTTPS ou sem medições", "Publicado; medições incompletas", "Publicado; metas cumpridas e medidas", "Metas cumpridas com margem; medições em mais de um dispositivo e rede"],
        ["Privacidade e acessibilidade (20 %)", "Pedidos a terceiros não identificados; sem entrada", "Entrada sem explicação do processamento ou sem alternativa", "Entrada com explicação; sem pedidos a terceiros; mensagens acessíveis", "Tudo o anterior, com alternativa sem câmara e revisão de acessibilidade documentada"],
        ["Direitos e documentação (15 %)", "Materiais de terceiros sem fonte", "Fontes indicadas, licenças incompletas", "Fontes e licenças completas; declaração de IA", "Atribuições TASL corretas, licença própria escolhida e justificada, declaração de IA precisa"],
    ]))
    out.append('</div></section>\n')

    out.append(sec(6, "Adaptações"))
    out.append('<ul class="estreito">'
               '<li><strong>Vários alvos.</strong> O compilador aceita várias imagens num só <code>.mind</code>; cada uma tem um <code>targetIndex</code> (0, 1, 2…). '
               'Para seguir mais do que um ao mesmo tempo, use <code>maxTrack</code> no componente <code>mindar-image</code>.</li>'
               '<li><strong>Rosto em vez de imagem.</strong> O MindAR também faz rastreio facial (<code>mindar-face</code>), útil para máscaras e adereços.</li>'
               '<li><strong>Sem marcadores.</strong> Em Android, a sessão <code>immersive-ar</code> da WebXR Device API pousa objetos no chão. Fica de fora quem usa iPhone.</li>'
               '<li><strong>Património.</strong> Use reproduções autorizadas de obras do acervo local como alvos. O Módulo 4 trata das autorizações.</li>'
               '<li><strong>Turmas sem smartphone para todos.</strong> Os Módulos 2 e 3 fazem-se com a webcam do computador; o smartphone pode ser partilhado no teste final.</li>'
               '</ul></div></section>\n')

    out.append(sec(7, "Numa plataforma"))
    out.append('<ul class="estreito">'
               '<li><strong>Pacote web.</strong> Descomprima e publique a pasta num servidor com HTTPS: o recurso e os exemplos ficam acessíveis num só endereço.</li>'
               '<li><strong>SCORM 1.2.</strong> O pacote <code>_SCORM12.zip</code> importa-se como atividade SCORM no Moodle. O recurso envia ao Moodle a média das autoavaliações já feitas como nota (0 a 100) '
               'e marca a atividade como concluída quando as quatro estão feitas.</li>'
               '<li><strong>Os exemplos dentro do Moodle.</strong> Abrem num separador novo, servidos pela plataforma por HTTPS, por isso a câmara deve funcionar. Confirme na sua instalação: algumas plataformas servem os pacotes noutro domínio ou com cabeçalhos que bloqueiam a câmara.</li>'
               '</ul></div></section>\n')

    out.append(sec(8, "Qualidade: lista de verificação"))
    out.append('<p class="estreito">As nove dimensões são as do Learning Object Review Instrument (Leacock &amp; Nesbit, 2007). É uma autoavaliação dos autores, não uma revisão independente.</p>')
    out.append(_tabela("Qualidade", ["Dimensão", "Como o recurso responde"], [
        ["Qualidade do conteúdo", "Conceitos com fontes académicas indicadas; afirmações técnicas confirmadas no código das bibliotecas usadas e em testes automáticos; estado de compatibilidade datado."],
        ["Alinhamento com os objetivos", "Cada módulo começa pelos objetivos e cada objetivo tem uma evidência (secção 2)."],
        ["Feedback e adaptação", "Pontos de verificação com resposta escondida; autoavaliação comentada; desafios abertos ao contexto do estudante."],
        ["Motivação", "Resultado visível desde o Módulo 2; o estudante trabalha sobre imagens e modelos seus."],
        ["Apresentação", "Passos curtos; código com números de linha e explicação em tabela; capturas dos exemplos a funcionar."],
        ["Usabilidade da interação", "Funciona sem instalação e sem conta; modo passo a passo; andamento guardado; computador e smartphone."],
        ["Acessibilidade", "Navegação por teclado, texto alternativo, estados anunciados a leitores de ecrã; os exemplos usam mensagens HTML acessíveis e o Exemplo 4 oferece uma alternativa sem câmara."],
        ["Reutilização", "Licenças abertas; dados separados do código; geradores e fontes incluídos em <code>fonte/</code>; exemplos autónomos."],
        ["Conformidade com normas", "HTML validado; metadados schema.org; pacote SCORM 1.2; exemplos baseados em normas abertas (glTF, HTTPS, getUserMedia)."],
    ]))
    out.append('</div></section>\n')

    out.append(sec(9, "Limitações"))
    out.append('<ul class="estreito">'
               '<li>Os exemplos foram testados com uma câmara simulada num navegador sem ecrã, e não em smartphones reais. Teste-os antes da primeira utilização.</li>'
               '<li>O estado de compatibilidade dos navegadores (em particular o Safari e a WebXR Device API) é o de novembro de 2026 e muda depressa.</li>'
               '<li>O MindAR 1.2.5 é mantido por um pequeno grupo de programadores; a escolha de uma biblioteca aberta reduz, mas não elimina, o risco de abandono.</li>'
               '<li>O rastreio de imagem precisa de luz razoável e de alvos com textura; em espaços escuros ou com reflexos, a experiência degrada-se.</li>'
               '<li>O pacote SCORM regista as autoavaliações, não o projeto final, que tem de ser avaliado pelo docente.</li>'
               '</ul></div></section>\n')

    out.append(sec(10, "Licença, atribuição e adaptação"))
    out.append('<p class="estreito">Pode adaptar o recurso (por exemplo, trocar o cartaz por uma obra do seu acervo ou acrescentar um módulo), desde que atribua a autoria e partilhe a adaptação com a licença CC BY-SA 4.0. '
               'Os textos estão em <code>fonte/construir/conteudo/</code> e o sítio volta a gerar-se com dois comandos (ver o README).</p>'
               '<p class="estreito"><strong>Como citar:</strong> %s</p>'
               '<h3>Referências</h3><ul class="estreito">'
               '<li>Azuma, R. T. (1997). A survey of augmented reality. <i>Presence: Teleoperators and Virtual Environments, 6</i>(4), 355-385.</li>'
               '<li>Leacock, T. L., &amp; Nesbit, J. C. (2007). A framework for evaluating the quality of multimedia learning resources. <i>Educational Technology &amp; Society, 10</i>(2), 44-59.</li>'
               '<li>Milgram, P., &amp; Kishino, F. (1994). A taxonomy of mixed reality visual displays. <i>IEICE Transactions on Information and Systems, E77-D</i>(12), 1321-1329.</li>'
               '<li>Qiao, X., Ren, P., Dustdar, S., Liu, L., Ma, H., &amp; Chen, J. (2019). Web AR: A promising future for mobile augmented reality. <i>Proceedings of the IEEE, 107</i>(4), 651-666.</li>'
               '<li>Rauschnabel, P. A., Felix, R., Hinsch, C., Shahab, H., &amp; Alt, F. (2022). What is XR? Towards a framework for augmented and virtual reality. <i>Computers in Human Behavior, 133</i>, 107289.</li>'
               '<li>Skarbez, R., Smith, M., &amp; Whitton, M. C. (2021). Revisiting Milgram and Kishino\'s reality-virtuality continuum. <i>Frontiers in Virtual Reality, 2</i>, 647997.</li>'
               '</ul></div></section>\n</main>\n' % _apa(curso))
    out.append(g.rodape())
    return "".join(out)


def textos(g, numeros):
    curso = g.curso
    mods = "\n".join("- **Módulo %s · %s** (%s, %s): %s" % (m["num"], m["titulo"], m["tipo"].lower(), m["duracao"], m["resumo"]) for m in curso["modulos"])
    citar = _apa(curso).replace("<i>", "*").replace("</i>", "*").replace("&amp;", "&")
    autores = ", ".join(a["nome"] for a in curso["autores"])
    readme = """# %(titulo)s

[![DOI](https://zenodo.org/badge/DOI/%(doi_conceito)s.svg)](https://doi.org/%(doi_conceito)s)

![Realidade aumentada na Web com MindAR: do cartaz impresso ao smartphone, sem instalar nada](media/capa-rea-v2.jpg)

**Ver em linha:** %(site)s

Recurso educativo aberto (REA) com quatro módulos sobre realidade aumentada na Web: experiências que abrem no navegador do smartphone a partir de um cartaz, sem instalar nenhuma aplicação, feitas com A-Frame e MindAR.

- **Autores:** %(autores)s
- **Versão:** %(versao)s (%(ano)s)
- **Língua:** português (Portugal)
- **Licenças:** textos, esquemas, cartaz, modelo e som em CC BY-SA 4.0; código em MIT (ver `LICENCA.md`)
- **Zenodo:** https://doi.org/%(doi_conceito)s (todas as versões; abre sempre a mais recente)
- **Repositório:** %(repositorio)s

## Como usar

Descomprima a pasta e abra `index.html` num navegador. Para ler o recurso não precisa de internet nem de instalar nada.

Os exemplos **têm de ser abertos através de um servidor**, porque o navegador bloqueia o carregamento do alvo e dos modelos quando a página é aberta com duplo clique, e porque a câmara exige HTTPS fora de `localhost`: no computador, na pasta do recurso, `python -m http.server 8000` e depois `http://localhost:8000/exemplos/`; no smartphone, publique a pasta num alojamento com HTTPS (o Módulo 2 explica como, com o GitHub Pages).

Para uma plataforma como o Moodle, use o pacote `_SCORM12.zip` (SCORM 1.2).

## Os módulos

%(mods)s

## Pastas

```
index.html                 página inicial, com os exemplos e a ficha do recurso
modulo-1.html … modulo-4.html
glossario.html, guia-docente.html
exemplos/                  quatro exemplos, a ferramenta de compilação, o cartaz, o alvo, o modelo e o som
exemplos/vendor/           A-Frame 1.8.0 e MindAR 1.2.5 (MIT), com os avisos de licença
css/, js/, fontes/, media/ estilo, comportamento, tipos de letra e imagens
fonte/                     textos dos módulos (Python), dados (JSON) e programas que geram o sítio
scorm.html                 ligação ao LMS (só no pacote SCORM)
```

## Gerar de novo

Os textos dos módulos estão em `fonte/construir/conteudo/` (um ficheiro Python por módulo). Para gerar o sítio de novo, com Python 3, monte uma pasta com `construir/` e `dados/` (copiados de `fonte/`), `exemplos/` e `fontes/` (copiados do pacote) e `site/media/` (copiado de `media/`), e corra:

```
python3 construir/conteudo/escrever.py
python3 construir/gerar.py
```

`construir/imagens.py` só é preciso se refizer as capturas (pede Pillow e a pasta `capturas/`).

## Versões

- **1.0.1** (5 de dezembro de 2026): “smartphone” em vez de “telemóvel” em todo o recurso, incluindo o título; ordem dos autores e DOI na citação; ficha de planificação e critérios de qualidade na página inicial; correção da explicação sobre `file://` (o que falha é o carregamento do alvo, não a câmara); imagem de partilha.
- **1.0** (5 de dezembro de 2026): primeira versão (DOI 10.5281/zenodo.24867789).

## Como citar

%(citar)s
""" % {"titulo": TITULO_LONGO, "autores": autores, "versao": curso["versao"], "ano": curso["ano"], "mods": mods, "citar": citar, "doi": curso["doi"], "doi_conceito": curso["doi_conceito"], "site": curso["site"], "repositorio": curso["repositorio"]}
    licenca = """# Licenças

## Conteúdos: CC BY-SA 4.0

Os textos, os esquemas, as capturas, o cartaz (`exemplos/alvo/cartaz.png`), o modelo (`exemplos/modelos/pavilhao.glb`) e o som (`exemplos/sons/sino.mp3`) de *%(titulo)s* (c) %(ano)s %(autores)s estão licenciados com a Creative Commons Atribuição-CompartilhaIgual 4.0 Internacional: https://creativecommons.org/licenses/by-sa/4.0/deed.pt

## Código: MIT

O código dos exemplos, destas páginas (`js/`, `css/`) e dos programas em `fonte/`:

Copyright (c) %(ano)s %(autores)s

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

## Componentes de terceiros

- A-Frame 1.8.0, licença MIT: `exemplos/vendor/LICENCA-aframe.txt`
- MindAR 1.2.5, licença MIT: `exemplos/vendor/LICENCA-mindar.txt` (também em `exemplos/vendor/mindar-compilador/`)
- Space Grotesk e JetBrains Mono, SIL Open Font License 1.1: `fontes/`
""" % {"titulo": TITULO_LONGO, "ano": curso["ano"], "autores": autores}
    meta = json.dumps({
        "titulo": TITULO_LONGO, "autores": [a["nome"] for a in curso["autores"]], "versao": curso["versao"], "ano": curso["ano"],
        "doi": curso["doi"], "doi_todas_as_versoes": curso["doi_conceito"], "site": curso["site"], "repositorio": curso["repositorio"],
        "lingua": "pt-PT", "tipo": "Recurso educativo aberto (quatro módulos, exemplos de código, guia do docente)",
        "licencas": {"conteudos": "CC-BY-SA-4.0", "codigo": "MIT"}, "origem": curso["origem"],
        "modulos": [{"numero": m["num"], "titulo": m["titulo"], "tipo": m["tipo"], "duracao": m["duracao"],
                     "passos": numeros[m["id"]]["total"], "pontos_de_controlo": numeros[m["id"]]["checkpoints"]} for m in curso["modulos"]],
        "dependencias": {"A-Frame": "1.8.0 (MIT)", "MindAR": "1.2.5 (MIT)"},
        "palavras_chave": ["recursos educativos abertos", "realidade aumentada", "WebXR", "WebAR", "MindAR", "A-Frame", "glTF", "privacidade", "acessibilidade"],
        "verificacao": "Exemplos testados automaticamente em Chrome com câmara simulada; não testados em smartphones reais.",
    }, ensure_ascii=False, indent=1)
    return {"README.md": readme, "LICENCA.md": licenca, "metadados.json": meta}
