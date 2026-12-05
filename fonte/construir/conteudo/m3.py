from base import *

TITULO = "Modelos 3D, animação e interação"


def modelo():
    p0 = parte("abertura", "", [
        capa("Modelos 3D, animação e interação",
             "Trocar a caixa por um modelo 3D, pô-lo de pé e a rodar, e fazê-lo responder ao toque com um som. Pelo caminho: o formato glTF, o peso dos ficheiros e as armadilhas que mais tempo fazem perder.",
             "Módulo prático · glTF 2.0 · componente animation · cursor e sound"),
        passo("objetivos", "Antes de começar", "No fim deste módulo, é capaz de…", [
            L(["Preparar um modelo em glTF binário (.glb) e verificar o tamanho, a orientação e o peso.",
               "Acertar a escala e a orientação de um modelo em relação ao alvo.",
               "Animar propriedades com o componente <code>animation</code> e evitar os erros que param a cena sem aviso.",
               "Tornar um modelo tocável e tocar um som em resposta, respeitando as regras de reprodução automática.",
               "Dar indicações acessíveis a quem usa (alvo encontrado, alvo perdido)."], True),
            C("nota", "Parte do princípio de que terminou o Módulo 2: tem o servidor local a funcionar e sabe abrir os exemplos."),
        ], 5),
    ])
    p1 = parte("gltf", "O formato, onde encontrar modelos e como os preparar.", [
        seccao("sec1", "Parte 1", "O modelo 3D", "O glTF está para o 3D na Web como o JPEG está para a fotografia."),
        passo("formato", "1.1 · Conceito", "glTF e GLB", [
            P("O <strong>glTF 2.0</strong> é uma norma aberta do Khronos Group para transmitir e mostrar modelos 3D. Guarda a geometria, os materiais (PBR: cor de base, rugosidade, metal), as texturas, a hierarquia de objetos e as animações. Existe em duas formas:"),
            T(["Forma", "Ficheiros", "Quando usar"], [
                ["<code>.gltf</code>", "Um JSON legível, mais um <code>.bin</code> com a geometria e as imagens das texturas", "Para inspecionar ou editar à mão"],
                ["<code>.glb</code>", "Um único ficheiro binário com tudo lá dentro", "Para publicar: um só pedido, nada se perde ao copiar"]]),
            P("<strong>Onde obter modelos:</strong> criá-los no Blender (<em>File › Export › glTF 2.0</em>, formato <em>glTF Binary</em>, com <em>+Y Up</em> ligado), descarregá-los de bibliotecas com licença explícita, como o Poly Haven (CC0) ou o Sketchfab (filtrar por licenças Creative Commons), ou digitalizá-los por fotogrametria."),
            C("aviso", "Antes de usar um modelo de terceiros, registe o autor, o endereço e a licença. Vai precisar disso no Módulo 4."),
            P("Para ver um modelo antes de o pôr na cena, arraste-o para um visualizador no navegador, como o <a href=\"https://gltf-viewer.donmccurdy.com/\">glTF Viewer</a>: mostra as dimensões, os materiais e as animações, e avisa de erros."),
        ], 20),
        passo("escala", "1.2 · Conceito", "Escala e orientação", [
            P("O glTF mede em <strong>metros</strong> e põe o eixo Y para cima. O alvo do MindAR mede 1 de largura e tem o eixo Z a sair do cartaz. Daqui saem os dois acertos que quase todos os modelos precisam:"),
            L(["<strong>Escala.</strong> Um modelo de 1 m de largura ocupa a largura inteira do cartaz. Um edifício exportado em tamanho real (30 m) fica 30 vezes maior do que o cartaz: comece por <code>scale=\"0.03 0.03 0.03\"</code> e ajuste.",
               "<strong>Orientação.</strong> Sem rotação, o “para cima” do modelo fica ao longo do cartaz, e o modelo aparece deitado. Para o pôr de pé, a sair da folha, roda-se 90° em X."]),
            F("ex2", "O Exemplo 2 a funcionar: um pavilhão de pedra com telhado de telha, de pé sobre o cartaz, visto de lado", 640, 480,
              "O pavilhão do Exemplo 2, de pé sobre o cartaz depois da rotação de 90° em X."),
            C("nota", "Se o modelo estiver de pernas para o ar, use −90 em vez de 90. Se estiver virado para o lado errado, acrescente uma rotação em Y no elemento de dentro."),
            V("Um modelo de uma estátua com 2 m de altura deve ocupar metade da altura de um cartaz A4 (1,4 na cena). Que escala usar?",
              "Metade da altura do cartaz é 0,7. 0,7 ÷ 2 = 0,35, por isso scale=\"0.35 0.35 0.35\"."),
        ], 20),
        passo("peso", "1.3 · Prática", "Pôr o modelo a dieta", [
            P("Cada megabyte é tempo de espera num smartphone com rede móvel, e a meta é ver a primeira imagem em RA em menos de 5 segundos. Valores de referência para uma experiência com um modelo:"),
            T(["Medida", "Meta"], [
                ["Tamanho do .glb", "Abaixo de 5 MB; idealmente abaixo de 2 MB"],
                ["Triângulos", "Algumas dezenas de milhares, não milhões"],
                ["Texturas", "1024 × 1024 píxeis chega para quase tudo; 2048 no máximo"]]),
            P("A ferramenta de linha de comandos <em>glTF Transform</em> reduz o peso sem abrir o Blender (precisa de Node.js):"),
            CODIGO("Terminal", "npx @gltf-transform/cli optimize entrada.glb saida.glb --compress quantize --texture-compress webp --texture-size 1024"),
            L(["<code>--compress quantize</code> guarda as coordenadas com menos casas decimais. O A-Frame lê o resultado sem mais nada. O pavilhão dos exemplos passou de 10,4 KB para 6,1 KB.",
               "<code>--texture-compress webp</code> e <code>--texture-size 1024</code> convertem as texturas para WebP e limitam o tamanho. É aqui que costuma estar a maior parte do peso."]),
            C("aviso", "<strong>Porque não Draco?</strong> A compressão Draco reduz mais a geometria, mas o navegador precisa de um descodificador, e o A-Frame vai buscá-lo, por omissão, a um servidor da Google (gstatic.com). É um pedido a terceiros (Módulo 1, 2.2). Se precisar de Draco, copie o descodificador para a pasta do projeto e indique-o na cena com <code>gltf-model=\"dracoDecoderPath: vendor/draco/\"</code>."),
        ], 25),
    ])
    p2 = parte("animar", "O Exemplo 2 linha a linha e o componente animation.", [
        seccao("sec2", "Parte 2", "Animação", "Um modelo que roda devagar mostra-se a si próprio, sem que a pessoa tenha de andar à volta do cartaz."),
        passo("ex2-codigo", "2.1 · Leitura de código", "Exemplo 2: um modelo que roda sobre o cartaz", [
            CODIGO("exemplos/exemplo-2-modelo.html (o corpo)", ficheiro="exemplos/exemplo-2-modelo.html", de=13, ate=39),
            BOTAO("exemplos/exemplo-2-modelo.html", "Abrir o Exemplo 2"),
            T(["Linhas", "O que fazem"], [
                ["19 a 21", "<code>a-assets</code> carrega o modelo antes de a cena começar. O elemento fica com um <code>id</code> para ser usado depois (<code>#pavilhao</code>)."],
                ["26 e 27", "Uma luz ambiente e uma luz direcional. Sem luzes próprias, os materiais PBR ficam escuros ou sem relevo."],
                ["32", "O elemento de fora roda 90° em X e põe o modelo de pé."],
                ["33 a 35", "O elemento de dentro tem o modelo, a escala e a animação. Roda à volta do seu próprio Y, que agora sai do cartaz."]]),
        ], 20),
        passo("pai-filho", "2.2 · Conceito", "Porque são precisos dois elementos", [
            P("Se a rotação de 90° e a animação ficarem no mesmo elemento, a animação substitui a rotação: <code>from: 0 0 0</code> apaga os 90° e o modelo volta a deitar-se, a rodar à volta do eixo errado."),
            P("Com dois elementos, cada transformação fica no seu sítio: o pai orienta, o filho anima. É o mesmo princípio dos grupos no Blender ou dos objetos vazios no Unity."),
            CODIGO("Errado", '<a-entity gltf-model="#pavilhao" rotation="90 0 0"\n          animation="property: rotation; from: 0 0 0; to: 0 360 0; dur: 8000; loop: true"></a-entity>'),
            CODIGO("Certo", '<a-entity rotation="90 0 0">\n  <a-entity gltf-model="#pavilhao"\n            animation="property: rotation; from: 0 0 0; to: 0 360 0; dur: 8000; loop: true"></a-entity>\n</a-entity>'),
        ], 10),
        passo("animation", "2.3 · Referência", "O componente animation", [
            T(["Propriedade", "Exemplo", "Nota"], [
                ["property", "rotation, position, scale, material.opacity", "O que muda"],
                ["from e to", "0 0 0 e 0 360 0", "Valores de início e de fim, separados por espaços"],
                ["dur", "8000", "Duração em <strong>milissegundos</strong>"],
                ["easing", "linear, easeInOutQuad, easeOutElastic", "A curva do movimento"],
                ["loop", "true, ou um número de repetições", "Sem loop, corre uma vez"],
                ["dir", "alternate", "Vai e volta"],
                ["startEvents", "click, targetFound", "Só começa quando o elemento recebe esse evento"]]),
            P("Para ter mais do que uma animação no mesmo elemento, dê-lhes nomes: <code>animation__roda</code>, <code>animation__toque</code>."),
            C("aviso", "<strong>Três erros que param tudo sem mensagem clara:</strong> um nome de <code>easing</code> que não existe (por exemplo <code>easeInOut</code>, sem o tipo de curva) faz a cena parar; <code>dur: 8</code> são 8 milissegundos e a animação parece não acontecer; e <code>startEvents</code> tem de estar no elemento que recebe o evento, que, num toque, é o elemento tocado e não o pai."),
            V("A animação animation=\"property: position; to: 0 0 0.5; dur: 2; easing: easeOut\" não faz nada. Quais são os dois problemas?",
              "dur: 2 são 2 milissegundos (devia ser, por exemplo, 2000) e easeOut não é um nome válido: tem de indicar a curva, como easeOutQuad ou easeOutCubic."),
        ], 25, cp=True),
    ])
    p3 = parte("interagir", "Toque, som e avisos para quem usa.", [
        seccao("sec3", "Parte 3", "Interação", "A pessoa toca no pavilhão, ele cresce por um instante e ouve-se um sino."),
        passo("ex3-codigo", "3.1 · Leitura de código", "Exemplo 3: tocar no modelo e ouvir um som", [
            CODIGO("exemplos/exemplo-3-interacao.html (a cena)", ficheiro="exemplos/exemplo-3-interacao.html", de=18, ate=47),
            CODIGO("exemplos/exemplo-3-interacao.html (o guião)", ficheiro="exemplos/exemplo-3-interacao.html", de=49, ate=67),
            BOTAO("exemplos/exemplo-3-interacao.html", "Abrir o Exemplo 3"),
        ], 20),
        passo("toque", "3.2 · Explicação", "Tornar um modelo tocável", [
            L(["<code>cursor=\"rayOrigin: mouse\"</code> lança um raio a partir do ponto onde o dedo (ou o rato) toca, em vez de partir do centro do ecrã. <code>fuse: false</code> desliga o “olhar fixo para clicar”, próprio dos visores.",
               "<code>raycaster=\"objects: .clicavel\"</code> limita o teste aos elementos com essa classe: é mais rápido e evita tocar sem querer no plano do alvo.",
               "<code>far: 100000</code> é a parte menos óbvia. O MindAR coloca o alvo muito longe da câmara, em unidades da cena, e o raio por omissão só chega a 1000. Sem este valor, o toque nunca atinge o modelo e não aparece nenhum erro."]),
            F("ex3", "O Exemplo 3 depois de um toque: o pavilhão sobre o cartaz e, em baixo, a mensagem Toques: 1", 640, 480,
              "O Exemplo 3, testado com câmara simulada: o toque no centro do ecrã atingiu o pavilhão e o contador passou a 1."),
            C("certo", "Ao tocar no pavilhão, ele cresce e volta ao tamanho normal, e o contador aumenta."),
        ], 20, cp=True),
        passo("som", "3.3 · Explicação", "O som e as regras de reprodução automática", [
            P("Os navegadores não deixam uma página emitir som antes de a pessoa interagir com ela. Por isso o componente <code>sound</code> tem <code>autoplay: false</code> e o som só toca dentro do evento de toque. O guião faz três coisas:"),
            L(["obtém o contexto de áudio do A-Frame e, se estiver suspenso, retoma-o (<code>ctx.resume()</code>);",
               "para o som, se ainda estiver a tocar (<code>stopSound</code>), para que toques seguidos recomecem do princípio;",
               "toca-o (<code>playSound</code>)."], True),
            P("<code>positional: false</code> faz o som ouvir-se igual nos dois ouvidos. Com <code>positional: true</code>, o volume e o lado mudam com a posição do modelo, o que é interessante com auscultadores, mas, em RA de cartaz, a câmara está sempre à frente."),
            C("nota", "Use sons curtos em MP3 ou OGG, com poucas dezenas de KB. O sino dos exemplos tem 1,2 segundos e 10 KB."),
        ], 15),
        passo("avisos", "3.4 · Acessibilidade", "Dizer a quem usa o que está a acontecer", [
            P("Numa experiência de RA, a pessoa nem sempre sabe se a câmara já encontrou o alvo. O MindAR emite dois eventos no elemento do alvo, <code>targetFound</code> e <code>targetLost</code>, e o Exemplo 3 usa-os para mudar uma mensagem no ecrã."),
            L(["A mensagem é texto HTML por cima da cena, e não texto 3D: lê-se melhor, adapta-se ao tamanho de letra do sistema e é lida pelos leitores de ecrã.",
               "<code>role=\"status\"</code> e <code>aria-live=\"polite\"</code> fazem o leitor de ecrã anunciar cada mudança sem interromper.",
               "As instruções dizem o que fazer (“Aponte a câmara para o cartaz”, “Toque no pavilhão”) e não apenas o estado técnico."]),
            C("aviso", "O texto 3D do A-Frame (<code>a-text</code>) vai buscar o tipo de letra a cdn.aframe.io: é outro pedido a terceiros. Para texto dentro da cena, copie o tipo de letra para a pasta do projeto."),
            V("Porque é que a mensagem do Exemplo 3 usa aria-live=\"polite\" e não um alerta?",
              "Porque muda a cada toque e sempre que o alvo aparece ou desaparece. Um alerta interromperia o leitor de ecrã de cada vez; polite espera por uma pausa."),
        ], 15),
        passo("desafio", "Desafio", "O seu modelo no seu alvo", [
            L(["Escolha ou crie um modelo com licença que permita a reutilização e registe a fonte.",
               "Otimize-o com o glTF Transform e confirme que fica abaixo de 5 MB.",
               "Ponha-o no alvo do desafio do Módulo 2, de pé e com a escala certa.",
               "Acrescente uma animação contínua e uma resposta ao toque (animação, som ou ambas).",
               "Acrescente as mensagens de alvo encontrado e perdido, com instruções."], True),
            C("nota", "Teste no smartphone, com rede móvel e não com Wi-Fi, e cronometre quanto tempo demora até à primeira imagem em RA."),
        ], 90, cp=True),
    ])
    return {"titulo": TITULO, "partes": [p0, p1, p2, p3]}


QUIZ = [
    {"p": "Qual é a vantagem principal do .glb em relação ao .gltf para publicar?", "o": ["Tem mais qualidade", "Junta tudo num único ficheiro", "Só o .glb suporta animações", "O A-Frame não lê .gltf"], "c": 1,
     "r": "Um único ficheiro significa um só pedido e nenhuma textura perdida ao copiar a pasta."},
    {"p": "Um modelo aparece deitado sobre o cartaz em vez de estar de pé. O que fazer?", "o": ["Aumentar a escala", "Rodar 90° em X num elemento pai", "Mudar a luz", "Compilar o alvo de novo"], "c": 1,
     "r": "O glTF tem Y para cima; no alvo, o eixo que sai do cartaz é o Z. A rotação de 90° em X alinha os dois."},
    {"p": "Porque se usa --compress quantize em vez de Draco nos exemplos?", "o": ["Porque reduz mais", "Porque o A-Frame lê o resultado sem descodificador e sem pedidos a outros servidores", "Porque o Draco não funciona em smartphones", "Porque o quantize também comprime as texturas"], "c": 1,
     "r": "O descodificador Draco é descarregado, por omissão, de gstatic.com, o que é um pedido a terceiros."},
    {"p": "A animação com dur: 5 não se vê. Porquê?", "o": ["dur está em milissegundos", "Falta loop", "Falta startEvents", "O modelo não tem animação própria"], "c": 0,
     "r": "dur: 5 são 5 milissegundos. Para 5 segundos, dur: 5000."},
    {"p": "Porque é que o raycaster do Exemplo 3 tem far: 100000?", "o": ["Para tocar em objetos fora do ecrã", "Porque o MindAR coloca o alvo muito longe da câmara e o raio por omissão só chega a 1000", "Para poupar bateria", "Porque o cursor segue o rato"], "c": 1,
     "r": "Sem este valor, o raio acaba antes de chegar ao modelo e o toque não tem efeito, sem nenhum erro."},
    {"p": "Porque é que o som não pode tocar sozinho quando o alvo é encontrado?", "o": ["Porque o MindAR desliga o áudio", "Porque os navegadores só permitem som depois de um gesto da pessoa", "Porque o MP3 não é suportado", "Porque o som posicional é obrigatório"], "c": 1,
     "r": "É a regra de reprodução automática: o primeiro som tem de vir de um toque ou clique."},
]
