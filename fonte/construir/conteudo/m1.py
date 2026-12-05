from base import *

TITULO = "Fundamentos da realidade expandida na Web"


def modelo():
    p0 = parte("abertura", "", [
        capa("Fundamentos da realidade expandida na Web",
             "O vocabulário e os critérios que sustentam o resto do recurso: o que torna uma experiência “realidade aumentada”, porque é que a Web é um bom suporte para ela e que cuidados de segurança e de privacidade a acompanham.",
             "Módulo teórico-analítico · não é preciso programar"),
        passo("objetivos", "Antes de começar", "No fim deste módulo, é capaz de…", [
            L(["Distinguir realidade aumentada (RA), realidade virtual (RV), realidade mista (RM) e XR, com base no contínuo realidade-virtualidade e em revisões recentes.",
               "Verificar, numa experiência concreta, os três critérios de Azuma: combinar real e virtual, ser interativa em tempo real e ter registo 3D.",
               "Descrever o paradigma da Web imersiva aberta face às aplicações nativas e os quatro modos de funcionamento no navegador.",
               "Explicar porque é que o acesso à câmara exige contexto seguro (HTTPS) e consentimento, e como o processamento local reduz os riscos de privacidade.",
               "Avaliar criticamente experiências WebXR em património, educação e comunicação."], True),
            C("nota", "Cada secção termina com um <strong>ponto de verificação</strong>. Tente responder sem olhar para o texto e só depois abra a resposta."),
        ], 3),
    ])
    p1 = parte("conceitos", "O contínuo realidade-virtualidade, as revisões recentes e os critérios de Azuma.", [
        seccao("sec1", "Parte 1", "Do real ao virtual", "Antes de ancorar um modelo 3D a um cartaz, é preciso saber o que faz de uma experiência “realidade aumentada”."),
        passo("continuo", "1.1 · Leitura guiada", "O contínuo realidade-virtualidade", [
            P("Milgram e Kishino (1994) propuseram que o mundo real e um mundo totalmente sintético não são opostos isolados, mas os extremos de um espectro."),
            F("continuo", "Esquema do contínuo realidade-virtualidade: à esquerda o ambiente real, à direita o ambiente virtual; entre eles, a realidade mista, que inclui a realidade aumentada, perto do real, e a virtualidade aumentada, perto do virtual", 1200, 470),
            L(["<strong>Ambiente real:</strong> apenas objetos reais, vistos diretamente ou através de vídeo.",
               "<strong>Ambiente virtual (RV):</strong> integralmente sintetizado por computador.",
               "<strong>Realidade mista (RM):</strong> tudo o que fica entre os extremos, com objetos reais e virtuais apresentados juntos.",
               "<strong>Realidade aumentada (RA):</strong> a metade próxima do real; a base é o mundo físico, a que se acrescentam objetos virtuais.",
               "<strong>Virtualidade aumentada (VA):</strong> a metade próxima do virtual; o ambiente é sintético e nele entram elementos reais, como o vídeo das mãos de quem usa."]),
            P("Para classificar sistemas, os autores propõem três dimensões: a <strong>extensão do conhecimento do mundo</strong> (quanto o sistema sabe sobre os objetos reais), a <strong>fidelidade de reprodução</strong> e a <strong>extensão da metáfora de presença</strong> (do ecrã plano ao visor que envolve quem usa)."),
            V("Onde situaria, no contínuo, um mundo 3D totalmente sintético que mostra, numa janela, a imagem em direto de uma webcam?",
              "Na virtualidade aumentada: o ambiente dominante é sintético e a imagem da webcam é o elemento real que nele se insere."),
        ], 25),
        passo("revisoes", "1.2 · Leitura guiada", "O que mudou desde 1994", [
            P("<strong>Skarbez, Smith e Whitton (2021)</strong> revisitam o contínuo e defendem três ideias:"),
            L(["o contínuo é, na verdade, descontínuo: a realidade virtual perfeita é inalcançável, por isso qualquer realidade mediada por tecnologia é, em rigor, realidade mista;",
               "a definição de realidade mista deixa de exigir que real e virtual estejam no mesmo ecrã, e a análise deixa de se limitar à visão;",
               "a taxonomia revista tem três eixos: extensão do conhecimento do mundo, imersão e <strong>coerência</strong> (a consistência e a plausibilidade com que a experiência se comporta)."]),
            P("<strong>Rauschnabel et al. (2022)</strong> respondem à confusão de termos entre academia e indústria:"),
            L(["RA e RV têm diferenças fundamentais e devem ser tratadas como experiências distintas;",
               "a RA descreve-se num contínuo de <strong>presença local</strong>; a RV num contínuo de <strong>telepresença</strong>;",
               "“XR” não deve ser lido como abreviatura de <em>extended reality</em>: o “X” funciona como variável aberta para todos os formatos de realidade."]),
            C("nota", "A distinção prática: na RA, o espaço físico onde a pessoa está faz parte da experiência; na RV, torna-se dispensável."),
            V("Segundo Rauschnabel et al. (2022), o que distingue uma experiência de RA de uma de RV?",
              "Na RA, o ambiente físico local é parte indispensável da experiência (presença local). Na RV há telepresença e o local onde a pessoa está torna-se dispensável."),
        ], 30),
        passo("azuma", "1.3 · Conceito-chave", "Os três critérios de Azuma (1997)", [
            P("Azuma definiu a RA sem depender de nenhum equipamento. Um sistema é de RA se, ao mesmo tempo:"),
            L(["<strong>combina o real e o virtual</strong> na mesma vista;",
               "é <strong>interativo em tempo real</strong>: o conteúdo responde sem atraso percetível aos gestos e ao movimento da câmara;",
               "tem <strong>registo 3D</strong>: os objetos virtuais ficam alinhados com o espaço físico e mantêm posição, orientação e perspetiva quando a câmara se move."], True),
            T(["Formato", "Real + virtual", "Tempo real", "Registo 3D", "É RA?"], [
                ["Filme com efeitos visuais 3D", "Sim", "Não (pré-renderizado)", "Sim", "Não"],
                ["Fotografia ou vídeo 360°", "Não (espaço pré-captado)", "Sim (roda a vista)", "Não", "Não"],
                ["Texto ou ícones colados ao ecrã sobre o vídeo da câmara", "Sim", "Sim", "Não", "Não"],
                ["Modelo 3D que fica fixo sobre um cartaz enquanto o smartphone se move", "Sim", "Sim", "Sim", "Sim"]]),
            P("O terceiro critério é o que mais vezes falha, e é o que o rastreio de imagem do Módulo 2 resolve: é o rastreio que mantém o conteúdo preso ao objeto físico."),
            V("Um filtro de selfie com orelhas que acompanham a cabeça cumpre os três critérios? Porquê?",
              "Sim. Combina orelhas virtuais com o vídeo real, responde em tempo real e tem registo 3D, porque o rastreio facial mantém as orelhas alinhadas com a cabeça. É RA de rosto; o formato selfie não a exclui."),
        ], 25),
    ])
    p2 = parte("web", "Porque usar a Web, os quatro modos de funcionamento no navegador, a segurança e os domínios de aplicação.", [
        seccao("sec2", "Parte 2", "A Web imersiva", "Uma experiência que abre a partir de um endereço ou de um código QR, sem instalar nada."),
        passo("nativa", "2.1 · Conceito", "Da aplicação nativa à Web imersiva", [
            P("<strong>O problema das aplicações nativas.</strong> Instalar uma aplicação para ver uma única experiência cria fricção (espaço, tempo de descarga, desistência do público em museus e eventos) e prende o conteúdo a uma plataforma que pode desaparecer. O Meta Spark encerrou em janeiro de 2025 e o Adobe Aero foi descontinuado no fim de 2025: as experiências criadas nessas plataformas deixaram de funcionar."),
            P("<strong>A alternativa aberta.</strong> A Web imersiva (Qiao et al., 2019, falam de Web AR) corre no navegador, a partir de um endereço, e assenta em normas públicas: a WebXR Device API, do W3C, e o formato glTF, do Khronos Group. As vantagens são o acesso sem instalação, um único código para vários dispositivos e a longevidade, porque HTML, JavaScript e glTF não dependem de uma empresa."),
            T(["Modo", "O que faz", "Onde funciona"], [
                ["inline", "Cena 3D dentro da página, navegável com rato ou toque; não usa visor nem câmara", "Qualquer navegador com WebGL"],
                ["immersive-vr", "Sessão WebXR em estereoscopia, que assume o visor e segue a cabeça", "Visores, por exemplo o navegador do Meta Quest"],
                ["immersive-ar", "Sessão WebXR que usa o rastreio do sistema para detetar superfícies e ancorar objetos sem marcadores", "Chrome em Android"],
                ["WebAR por visão computacional", "Uma biblioteca JavaScript (MindAR, AR.js) lê o vídeo da câmara com getUserMedia e processa-o no dispositivo", "Android e iOS"]]),
            C("aviso", "O Safari em iOS e iPadOS não suporta a WebXR Device API (estado em novembro de 2026; confirme na tabela de compatibilidade do <a href=\"https://developer.mozilla.org/en-US/docs/Web/API/WebXR_Device_API\">MDN</a>). É por isso que este recurso usa o último modo, que funciona nos dois sistemas."),
            V("Porque é que este recurso não usa o modo immersive-ar?",
              "Porque o Safari em iOS e iPadOS não suporta a WebXR Device API, o que deixaria de fora parte do público. A WebAR por visão computacional, com getUserMedia, funciona em Android e em iOS."),
        ], 25),
        passo("seguranca", "2.2 · Conceito", "Segurança, permissões e privacidade", [
            L(["<strong>Contexto seguro.</strong> A câmara (getUserMedia) e os sensores de movimento só funcionam em páginas servidas por HTTPS ou em localhost. Uma página em HTTP simples não consegue pedir a câmara. Abrir o ficheiro com duplo clique (file://) também não serve, por outra razão: o navegador bloqueia o carregamento do alvo e dos modelos.",
               "<strong>Consentimento explícito.</strong> O navegador mostra sempre um pedido de permissão; nenhuma página liga a câmara em silêncio. Quem recusa fica sem experiência, por isso a página deve explicar para que serve a câmara antes de a pedir.",
               "<strong>Processamento local.</strong> Com A-Frame e MindAR, as imagens da câmara são processadas na memória e na placa gráfica do smartphone e não são enviadas para nenhum servidor. É a privacidade desde a conceção e por defeito (RGPD, art. 25.º).",
               "<strong>A garantia tem condições.</strong> Só vale se a página não fizer mais nada com o vídeo. Um serviço de estatísticas, um tipo de letra de terceiros ou uma biblioteca numa CDN fazem pedidos a outros servidores e expõem o endereço IP de quem usa.",
               "<strong>Desempenho.</strong> O código corre no ambiente isolado do navegador, com menos memória do que uma aplicação nativa. Duas metas para um smartphone de gama média: mais de 30 fotogramas por segundo e a primeira imagem em RA em menos de 5 segundos."]),
            C("certo", "Os exemplos deste recurso não fazem nenhum pedido a outros servidores: as bibliotecas, o modelo, o som e o alvo vão todos na pasta. Isso foi verificado no Módulo 4."),
            V("O que acontece se abrir uma página de RA servida por HTTP simples num smartphone?",
              "O navegador bloqueia o acesso à câmara fora de um contexto seguro, por isso a experiência não arranca ou mostra um erro."),
        ], 25),
        passo("dominios", "2.3 · Aplicação", "Onde a RA na Web faz sentido", [
            L(["<strong>Património, museologia e turismo.</strong> Sobrepor reconstituições 3D a ruínas, revelar camadas ocultas de uma pintura ou de uma tapeçaria sem tocar na obra, acrescentar modelos interativos a catálogos e postais.",
               "<strong>Educação e formação científica.</strong> Transformar manuais e fichas em laboratórios espaciais: moléculas, sistemas solares, órgãos ou geometrias que o estudante roda e observa.",
               "<strong>Comunicação visual, design e artes digitais.</strong> Cartazes culturais aumentados, embalagens e rótulos interativos, livros ilustrados e instalações que cruzam um suporte físico com uma camada computacional."]),
            C("nota", "A pergunta que acompanha todo o recurso: <strong>o que ganha a experiência por estar ancorada ao objeto físico, que não ganharia se fosse um simples vídeo?</strong>"),
            V("Escolha um dos três domínios e descreva, numa frase, uma experiência em que o registo 3D seja indispensável.",
              "Resposta aberta. Confirme que o exemplo precisa mesmo de que o conteúdo fique preso ao objeto (por exemplo, uma reconstituição que só faz sentido sobreposta à ruína) e não apenas de uma imagem por cima do vídeo."),
        ], 20),
    ])
    p3 = parte("pratica", "Dois exercícios para aplicar os conceitos em dispositivos reais.", [
        seccao("sec3", "Parte 3", "Pôr à prova", "Classificar experiências reais e diagnosticar o que o navegador permite."),
        passo("ex1", "Exercício 1", "Matriz de análise de três casos", [
            P("Escolha e teste três experiências imersivas na Web: <strong>A</strong>, uma experiência de RV ou um ambiente 3D navegável; <strong>B</strong>, uma experiência de RA com rastreio de imagem ou de superfície; <strong>C</strong>, um caso de fronteira (vídeo 360°, visualizador de modelo 3D isolado ou sobreposição 2D). Teste pelo menos um no smartphone."),
            P("Onde procurar: os <a href=\"https://immersive-web.github.io/webxr-samples/\">exemplos WebXR do W3C</a>, os <a href=\"https://hiukim.github.io/mind-ar-js-doc/examples/summary\">exemplos do MindAR</a> e os exemplos do <a href=\"https://aframe.io/\">A-Frame</a>."),
            T(["Campo", "O que registar"], [
                ["a) Identificação e evidência", "Nome, endereço, data do teste, dispositivo e navegador, captura de ecrã"],
                ["b) Posição no contínuo", "Ponto no contínuo de Milgram e Kishino, com justificação; modo de funcionamento na Web; leitura segundo Rauschnabel et al. (2022) ou Skarbez et al. (2021)"],
                ["c) Critérios de Azuma", "Sim ou não, com justificação, para cada critério; conclusão: é RA?"],
                ["d) Experiência de utilização", "Facilidade de acesso, fluidez, problemas encontrados; potencial em património, educação ou comunicação (3 a 5 linhas)"]]),
            C("nota", "O caso C vale pela discussão: escolha um em que a classificação seja discutível e assuma uma posição."),
        ], 90),
        passo("ex2", "Exercício 2", "Diagnóstico: o que o seu navegador permite", [
            L(["No smartphone, abra os exemplos WebXR do W3C e teste a amostra “Immersive AR Session”. Registe se aparece o botão para começar a sessão ou um aviso de funcionalidade não suportada.",
               "Abra um exemplo de rastreio de imagem do MindAR (ou o Exemplo 1 deste recurso, no Módulo 2) e registe o texto exato do pedido de permissão da câmara, o cadeado ou o https:// na barra de endereços e o que a página mostra se recusar a permissão.",
               "No computador, instale uma extensão que emule a WebXR (Immersive Web Emulator, no Chrome ou no Edge), abra uma cena e mova o visor virtual no painel do emulador."], True),
            T(["Dispositivo e navegador", "Botão de AR ou aviso", "Pedido de câmara (texto)", "HTTPS visível", "Observações"], [["(preencher)", "", "", "", ""]]),
            V("No Safari em iOS, a amostra “Immersive AR Session” mostra o botão para começar ou um aviso? E o exemplo do MindAR funciona?",
              "Mostra um aviso, porque o Safari não suporta a WebXR Device API. O exemplo do MindAR funciona, porque só precisa da câmara (getUserMedia) e de WebGL."),
        ], 60, cp=True),
        passo("leituras", "Leituras", "Para ler com uma pergunta na mão", [
            T(["Leitura", "Tipo", "Pergunta-guia"], [
                ["Milgram & Kishino (1994)", "Base", "Que tipo de sistema fica em cada ponto do contínuo, e porquê?"],
                ["Azuma (1997), secções 1 e 2", "Base", "Que três propriedades definem a RA e que formatos ficam de fora?"],
                ["Qiao et al. (2019)", "Base", "Que vantagens de acesso tem a Web AR e que desafios de desempenho levanta?"],
                ["Rauschnabel et al. (2022) ou Skarbez et al. (2021)", "Uma à escolha (acesso aberto, CC BY)", "O que muda, em relação a 1994, na definição de RA, RM e XR?"]]),
            L(["Azuma, R. T. (1997). A survey of augmented reality. <em>Presence: Teleoperators and Virtual Environments, 6</em>(4), 355-385.",
               "Milgram, P., &amp; Kishino, F. (1994). A taxonomy of mixed reality visual displays. <em>IEICE Transactions on Information and Systems, E77-D</em>(12), 1321-1329.",
               "Qiao, X., Ren, P., Dustdar, S., Liu, L., Ma, H., &amp; Chen, J. (2019). Web AR: A promising future for mobile augmented reality. <em>Proceedings of the IEEE, 107</em>(4), 651-666.",
               "Rauschnabel, P. A., Felix, R., Hinsch, C., Shahab, H., &amp; Alt, F. (2022). What is XR? Towards a framework for augmented and virtual reality. <em>Computers in Human Behavior, 133</em>, 107289. <a href=\"https://doi.org/10.1016/j.chb.2022.107289\">https://doi.org/10.1016/j.chb.2022.107289</a>",
               "Skarbez, R., Smith, M., &amp; Whitton, M. C. (2021). Revisiting Milgram and Kishino's reality-virtuality continuum. <em>Frontiers in Virtual Reality, 2</em>, 647997. <a href=\"https://doi.org/10.3389/frvir.2021.647997\">https://doi.org/10.3389/frvir.2021.647997</a>"]),
        ], 30),
    ])
    return {"titulo": TITULO, "partes": [p0, p1, p2, p3]}


QUIZ = [
    {"p": "No contínuo de Milgram e Kishino, onde fica a realidade aumentada?", "o": ["No extremo virtual", "Na metade da realidade mista próxima do real", "Na metade da realidade mista próxima do virtual", "Fora do contínuo"], "c": 1,
     "r": "A RA parte do mundo físico e acrescenta-lhe objetos virtuais; a virtualidade aumentada é a metade próxima do virtual."},
    {"p": "Qual dos três critérios de Azuma falha num texto colado ao ecrã por cima do vídeo da câmara?", "o": ["Combinar real e virtual", "Interatividade em tempo real", "Registo 3D", "Nenhum: é realidade aumentada"], "c": 2,
     "r": "O texto não fica alinhado com o espaço físico: se a câmara se mexer, ele não acompanha os objetos reais."},
    {"p": "Segundo Rauschnabel et al. (2022), como deve ler-se o “X” de XR?", "o": ["Como abreviatura de extended reality", "Como variável aberta para todos os formatos de realidade", "Como sinónimo de realidade mista", "Como marca de uma norma do W3C"], "c": 1,
     "r": "Os autores desaconselham a leitura como extended reality: o X funciona como variável (xReality)."},
    {"p": "Porque é que este recurso usa WebAR por visão computacional e não o modo immersive-ar?", "o": ["Porque é mais rápida", "Porque o Safari em iOS não suporta a WebXR Device API", "Porque não precisa de câmara", "Porque não precisa de HTTPS"], "c": 1,
     "r": "A visão computacional com getUserMedia funciona em Android e em iOS; o immersive-ar deixaria de fora quem usa iPhone."},
    {"p": "Porque é que uma página de RA não funciona quando se abre o ficheiro com duplo clique?", "o": ["Porque o ficheiro está corrompido", "Porque, em file://, o navegador bloqueia o carregamento do alvo e dos modelos", "Porque o MindAR precisa de internet", "Porque o A-Frame só corre no Chrome"], "c": 1,
     "r": "Em file://, os pedidos ao ficheiro .mind e aos modelos são tratados como vindos de outra origem e ficam bloqueados. A câmara pode até ligar, mas o alvo nunca chega a ser carregado."},
    {"p": "Quando é que o processamento local da imagem garante a privacidade de quem usa a experiência?", "o": ["Sempre, porque o MindAR não envia imagens", "Só se a página não fizer outros pedidos que exponham dados, como estatísticas ou bibliotecas em CDN", "Só em iOS", "Só se a página usar o modo immersive-ar"], "c": 1,
     "r": "O processamento local é uma propriedade da arquitetura, não da tecnologia: um pedido a terceiros já expõe o endereço IP."},
]
