from base import *

TITULO = "O primeiro cartaz aumentado"


def modelo():
    p0 = parte("abertura", "", [
        capa("O primeiro cartaz aumentado",
             "Do cartaz impresso ao smartphone: escolher uma boa imagem-alvo, compilá-la para o MindAR, escrever a primeira cena em A-Frame e pô-la a funcionar primeiro no computador e depois no smartphone, por HTTPS.",
             "Módulo prático · A-Frame 1.8.0 · MindAR 1.2.5"),
        passo("objetivos", "Antes de começar", "No fim deste módulo, é capaz de…", [
            L(["Escolher e preparar uma imagem que funcione bem como alvo de rastreio.",
               "Compilar a imagem num ficheiro <code>.mind</code>.",
               "Explicar, linha a linha, uma cena mínima de A-Frame com MindAR.",
               "Testar a cena no computador, com a webcam, através de um servidor local.",
               "Publicar a cena por HTTPS e abri-la no smartphone a partir de um código QR."], True),
            T(["Precisa de", "Para quê"], [
                ["A pasta <code>exemplos/</code> deste recurso", "Bibliotecas, cartaz, alvo compilado e os três exemplos"],
                ["Um editor de texto (por exemplo VS Code)", "Ler e alterar o código"],
                ["Python 3 ou a extensão Live Server do VS Code", "Servir as páginas em <code>http://localhost</code>"],
                ["Um computador com webcam e um smartphone", "Testar"],
                ["O cartaz impresso ou aberto noutro ecrã", "Ser o alvo"]]),
            C("nota", "As bibliotecas vão dentro da pasta (<code>vendor/</code>): os exemplos funcionam sem internet e não fazem pedidos a outros servidores."),
        ], 5),
    ])
    p1 = parte("alvo", "O que torna uma imagem reconhecível e como a transformar num ficheiro .mind.", [
        seccao("sec1", "Parte 1", "O alvo", "O MindAR não vê o cartaz como nós: procura nele pontos característicos e reconhece o padrão que formam."),
        passo("bom-alvo", "1.1 · Conceito", "O que faz uma boa imagem-alvo", [
            P("O rastreio de imagem compara cada fotograma da câmara com os <strong>pontos característicos</strong> guardados no alvo: cantos, cruzamentos e manchas de contraste que se mantêm reconhecíveis quando a imagem é vista de lado, de perto ou com outra luz."),
            T(["Funciona bem", "Funciona mal"], [
                ["Muito pormenor, distribuído por toda a imagem", "Grandes áreas lisas ou de cor uniforme"],
                ["Contraste forte", "Gradientes suaves e imagens desbotadas"],
                ["Formas irregulares, que não se repetem", "Padrões repetidos (azulejo, xadrez, riscas)"],
                ["Papel mate", "Papel brilhante, que reflete a luz"],
                ["Proporção semelhante à do objeto impresso", "Recortes diferentes do que vai ser impresso"]]),
            F("cartaz", "O cartaz de exemplo: formas geométricas coloridas espalhadas por toda a folha e, ao centro, uma caixa preta com o texto Realidade aumentada na Web", 1000, 1400,
              "O cartaz dos exemplos: formas irregulares por toda a área, contraste forte e nenhuma zona lisa grande."),
            V("Um logótipo branco sobre fundo azul liso daria um bom alvo? Porquê?",
              "Não. Tem poucos pontos característicos e quase todos na mesma zona; o resto é cor uniforme. O rastreio perde-se facilmente. Acrescentar textura ou uma ilustração em toda a área resolve."),
        ], 20),
        passo("compilar", "1.2 · Prática", "Compilar o alvo", [
            P("O MindAR não lê o PNG diretamente: lê um ficheiro <code>.mind</code> com os pontos característicos já calculados. Há duas formas de o obter."),
            L(["<strong>A ferramenta incluída neste recurso:</strong> <code>exemplos/ferramentas/compilar-alvo.html</code>. Abra-a pelo servidor local (Parte 3), escolha a imagem, carregue em <em>Compilar</em> e descarregue o ficheiro. Tudo acontece no seu navegador.",
               "<strong>O compilador do site do MindAR</strong> (<a href=\"https://hiukim.github.io/mind-ar-js-doc/tools/compile\">Image Targets Compiler</a>), que faz o mesmo e permite compilar várias imagens de uma vez."]),
            F("compilar", "A ferramenta Compilar um alvo para o MindAR depois de compilar o cartaz: a imagem escolhida, a barra de progresso completa e o botão Descarregar cartaz.mind", 900, 1000,
              "A ferramenta incluída: o cartaz de exemplo compilado em cerca de 30 segundos."),
            C("aviso", "Compile a mesma imagem que vai imprimir. Se recortar ou mudar a proporção depois, compile outra vez."),
            C("certo", "Tem um ficheiro <code>.mind</code> com algumas centenas de KB. O cartaz de exemplo dá 724 KB."),
        ], 20, cp=True),
    ])
    p2 = parte("cena", "A cena mínima, explicada linha a linha.", [
        seccao("sec2", "Parte 2", "A primeira cena", "Trinta linhas de HTML põem uma caixa vermelha em cima do cartaz."),
        passo("ex1-codigo", "2.1 · Leitura de código", "Exemplo 1: uma caixa sobre o cartaz", [
            CODIGO("exemplos/exemplo-1-caixa.html", ficheiro="exemplos/exemplo-1-caixa.html"),
            BOTAO("exemplos/exemplo-1-caixa.html", "Abrir o Exemplo 1"),
        ], 15),
        passo("ex1-explica", "2.2 · Explicação", "O que faz cada parte", [
            T(["Linhas", "O que fazem"], [
                ["9 e 10", "Carregam o A-Frame e o MindAR. A ordem importa: o MindAR acrescenta componentes ao A-Frame, por isso vem depois."],
                ["15", "<code>mindar-image</code> transforma a cena numa cena de RA: liga a câmara, mostra o vídeo por trás e procura o alvo descrito em <code>cartaz.mind</code>."],
                ["16 e 17", "Escondem os botões de RV e o pedido de acesso aos sensores, que esta experiência não usa."],
                ["20", "A câmara fica parada na origem. No MindAR, quem se move é o alvo: a biblioteca calcula onde está o cartaz e desloca o conteúdo para lá."],
                ["23", "<code>mindar-image-target</code> marca o elemento que fica preso ao alvo número 0 (o primeiro do ficheiro .mind). Tudo o que estiver dentro dele acompanha o cartaz."],
                ["25", "Um plano semitransparente com o tamanho do alvo, útil para ver se o registo está certo."],
                ["26", "A caixa: 0,2 acima do centro e 0,15 à frente do cartaz."]]),
            C("nota", "<strong>As unidades.</strong> No MindAR, a largura do alvo mede 1. Como o cartaz tem 1000 × 1400 píxeis, a altura mede 1,4. Um objeto com 0,4 de largura ocupa 40 % da largura do cartaz, seja ele A4 ou A0."),
            C("nota", "<strong>Os eixos.</strong> X para a direita, Y para cima ao longo do cartaz e Z a sair do cartaz em direção à câmara. Por isso a caixa tem Z positivo: está à frente da folha e não enterrada nela."),
            V("O que teria de mudar para a caixa ficar no canto inferior direito do cartaz, pousada sobre ele?",
              "A posição: X perto de 0,5 menos metade da largura da caixa (0,3), Y perto de −0,7 mais metade da altura (−0,5) e Z igual a metade da profundidade (0,15), para a face de trás tocar no cartaz. Por exemplo position=\"0.3 -0.5 0.15\"."),
        ], 25),
    ])
    p3 = parte("testar", "Servir a página, testar com a webcam e levar a cena para o smartphone.", [
        seccao("sec3", "Parte 3", "Testar e levar para o smartphone", "A câmara só funciona num contexto seguro: localhost no computador, HTTPS no smartphone."),
        passo("localhost", "3.1 · Prática", "Servir a pasta no computador", [
            P("Abrir o ficheiro com duplo clique não funciona: o endereço começa por <code>file://</code> e o navegador bloqueia o carregamento do <code>.mind</code> e dos modelos, porque trata esses pedidos como vindos de outra origem. No Chrome, a câmara até liga, mas o alvo nunca é reconhecido. É preciso um servidor local. Escolha uma das opções:"),
            CODIGO("Terminal, dentro da pasta exemplos/", "python -m http.server 8000"),
            P("Depois abra <code>http://localhost:8000/exemplo-1-caixa.html</code>. Em alternativa, no VS Code, instale a extensão <em>Live Server</em>, clique com o botão direito no ficheiro e escolha <em>Open with Live Server</em>."),
            L(["Aceite o pedido de acesso à câmara.",
               "Mostre o cartaz à webcam, impresso ou aberto no ecrã do smartphone (<code>alvo/cartaz.png</code>).",
               "Mova o cartaz devagar: a caixa deve acompanhá-lo, de frente e de lado."], True),
            F("ex1", "O Exemplo 1 a funcionar: o vídeo da câmara mostra o cartaz em cima de uma mesa e, sobre ele, um plano azul semitransparente e uma caixa vermelha", 1280, 720,
              "O Exemplo 1, testado com uma câmara simulada: o plano azul cobre o cartaz e a caixa vermelha está à frente dele."),
            C("certo", "A caixa aparece sobre o cartaz e acompanha-o quando o move."),
        ], 25, cp=True),
        passo("smartphone", "3.2 · Prática", "Publicar por HTTPS e abrir no smartphone", [
            P("No smartphone, <code>localhost</code> é o próprio smartphone, por isso é preciso pôr a pasta num servidor com HTTPS. O GitHub Pages é gratuito e chega para isto:"),
            L(["Crie um repositório público no GitHub (por exemplo <code>ra-cartaz</code>).",
               "Carregue o conteúdo da pasta <code>exemplos/</code> com <em>Add file › Upload files</em>, mantendo as subpastas.",
               "Em <em>Settings › Pages</em>, escolha <em>Deploy from a branch</em>, o ramo <code>main</code> e a pasta <code>/ (root)</code>.",
               "Espere um ou dois minutos e abra <code>https://&lt;utilizador&gt;.github.io/ra-cartaz/exemplo-1-caixa.html</code>.",
               "Gere um código QR para esse endereço e leia-o com o smartphone."], True),
            C("aviso", "Um repositório público fica visível para toda a gente. Não carregue imagens ou modelos de que não tenha os direitos (ver Módulo 4)."),
            P("Alternativas: Netlify Drop (arrastar a pasta para a página), Cloudflare Pages ou o servidor da sua instituição, desde que sirva por HTTPS."),
            C("certo", "O endereço começa por <code>https://</code>, o smartphone pede a câmara e a caixa aparece sobre o cartaz."),
        ], 40, cp=True),
        passo("problemas", "3.3 · Diagnóstico", "Problemas frequentes", [
            T(["Sintoma", "Causa provável", "O que fazer"], [
                ["Nenhum pedido de câmara", "Página servida por HTTP, fora de localhost", "Servir por HTTPS"],
                ["A câmara liga, o alvo nunca é encontrado e a consola mostra um erro de CORS", "Página aberta com duplo clique (file://)", "Servir por localhost ou HTTPS"],
                ["A câmara liga, mas nada aparece", "O .mind não corresponde à imagem mostrada, ou o caminho está errado", "Confirmar o caminho em imageTargetSrc e compilar de novo a imagem certa"],
                ["O conteúdo treme ou salta", "Alvo com pouco pormenor, pouca luz ou reflexos", "Melhorar a luz, usar papel mate, rever a imagem (1.1)"],
                ["O conteúdo aparece deitado ou de lado", "Os eixos do alvo (Z sai do cartaz)", "Rodar um elemento pai (Módulo 3)"],
                ["Funciona no computador e não no smartphone", "Ficheiros em falta no servidor ou maiúsculas e minúsculas nos nomes", "Comparar as pastas e os nomes; o GitHub Pages distingue Cartaz.mind de cartaz.mind"],
                ["Em iOS, a câmara não abre", "Página aberta no navegador interno de outra aplicação (Instagram, Facebook), que pode não dar acesso à câmara", "Abrir o endereço no Safari"]]),
            P("Para ver os erros: no computador, abra as ferramentas de programador (F12) e o separador <em>Console</em>. No Android, ligue o smartphone por USB e abra <code>chrome://inspect</code> no Chrome do computador."),
            V("A cena funciona em http://localhost:8000 no computador, mas não abre a câmara em http://192.168.1.20:8000 no smartphone. Porquê?",
              "localhost é tratado como contexto seguro; um endereço IP da rede local por HTTP não é. O smartphone bloqueia a câmara. A solução é servir por HTTPS."),
        ], 20),
        passo("desafio", "Desafio", "O seu próprio alvo", [
            L(["Escolha uma imagem sua (uma capa, um postal, uma página de manual) e verifique-a com os critérios de 1.1.",
               "Compile-a com a ferramenta incluída.",
               "Copie o Exemplo 1 para <code>meu-alvo.html</code>, mude o caminho do <code>.mind</code> e a proporção do plano (altura = altura da imagem ÷ largura).",
               "Ponha a caixa num ponto da imagem que tenha significado (sobre um título, uma personagem, um edifício).",
               "Publique e teste no smartphone."], True),
            C("nota", "Guarde o ficheiro: é a base do projeto final, no Módulo 4."),
        ], 50, cp=True),
    ])
    return {"titulo": TITULO, "partes": [p0, p1, p2, p3]}


QUIZ = [
    {"p": "Qual destas imagens daria o pior alvo?", "o": ["Uma ilustração com muito pormenor em toda a área", "Um padrão de azulejo repetido", "Uma fotografia de um mercado", "Um cartaz com formas irregulares"], "c": 1,
     "r": "Padrões repetidos geram pontos característicos iguais em vários sítios; o rastreio não sabe qual é qual."},
    {"p": "O que contém o ficheiro .mind?", "o": ["A imagem em alta resolução", "Os pontos característicos já calculados a partir da imagem", "O modelo 3D", "O código da cena"], "c": 1,
     "r": "O compilador analisa a imagem uma vez; no smartphone, o MindAR só compara o vídeo com esses pontos."},
    {"p": "No MindAR, qual é a largura do alvo nas unidades da cena?", "o": ["A largura em píxeis da imagem", "1", "21 cm", "Depende do smartphone"], "c": 1,
     "r": "A largura mede sempre 1 e a altura segue a proporção da imagem (1,4 para 1000 × 1400)."},
    {"p": "Para que lado aponta o eixo Z de um elemento dentro de mindar-image-target?", "o": ["Para a direita", "Para cima, ao longo do cartaz", "Para fora do cartaz, em direção à câmara", "Para dentro do cartaz"], "c": 2,
     "r": "Por isso a caixa tem Z positivo: fica à frente da folha."},
    {"p": "Porque é que a câmara fica parada na origem com look-controls desligado?", "o": ["Para poupar bateria", "Porque no MindAR é o alvo que se desloca na cena, não a câmara", "Porque o A-Frame não suporta câmaras móveis", "Para funcionar em iOS"], "c": 1,
     "r": "O MindAR calcula a posição do cartaz em relação à câmara e move o elemento do alvo."},
    {"p": "A página abre no smartphone por http://192.168.1.20:8000 mas a câmara não liga. O que resolve?", "o": ["Mudar de navegador", "Servir a página por HTTPS", "Compilar o alvo outra vez", "Desligar o modo de poupança de energia"], "c": 1,
     "r": "Fora de localhost, a câmara só funciona em contexto seguro, isto é, HTTPS."},
]
