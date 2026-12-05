from base import *

TITULO = "Publicar, avaliar e pensar a experiência"


def modelo():
    p0 = parte("abertura", "", [
        capa("Publicar, avaliar e pensar a experiência",
             "Uma experiência que funciona na secretária ainda não está pronta para o público. Este módulo trata do que falta: a página de entrada, o desempenho num smartphone real, a privacidade, a acessibilidade, os direitos de autor e a pergunta que dá sentido a tudo, a de saber o que ganha o conteúdo por estar ancorado ao objeto.",
             "Módulo de projeto · termina com o projeto final"),
        passo("objetivos", "Antes de começar", "No fim deste módulo, é capaz de…", [
            L(["Criar uma página de entrada que explica o uso da câmara antes de a pedir e oferece uma alternativa a quem não a pode usar.",
               "Medir o tempo até à primeira imagem em RA e a fluidez, e comparar com as metas.",
               "Verificar que a experiência não faz pedidos a terceiros.",
               "Rever a experiência com critérios de acessibilidade e de segurança física.",
               "Documentar as licenças do próprio trabalho e dos materiais de terceiros, e declarar o uso de IA.",
               "Justificar, por escrito, o valor acrescentado da ancoragem ao objeto físico."], True),
        ], 5),
    ])
    p1 = parte("entrada", "A página de entrada e o consentimento informado.", [
        seccao("sec1", "Parte 1", "Antes da câmara", "O pedido de permissão do navegador é seco e assusta. A página de entrada diz, antes dele, o que vai acontecer."),
        passo("ex4-codigo", "1.1 · Leitura de código", "Exemplo 4: página de entrada, consentimento e medição", [
            P("O Exemplo 4 junta o que se aprendeu nos módulos anteriores e acrescenta uma página de entrada. A câmara só liga quando a pessoa carrega em <em>Começar</em>."),
            CODIGO("exemplos/exemplo-4-entrada.html (a entrada)", ficheiro="exemplos/exemplo-4-entrada.html", de=23, ate=36),
            CODIGO("exemplos/exemplo-4-entrada.html (o arranque)", ficheiro="exemplos/exemplo-4-entrada.html", de=38, ate=41),
            CODIGO("exemplos/exemplo-4-entrada.html (o guião)", ficheiro="exemplos/exemplo-4-entrada.html", de=59, ate=103),
            BOTAO("exemplos/exemplo-4-entrada.html", "Abrir o Exemplo 4"),
        ], 20),
        passo("ex4-explica", "1.2 · Explicação", "O que a entrada resolve", [
            T(["Problema", "Como o Exemplo 4 o resolve"], [
                ["A câmara liga sem que a pessoa saiba porquê", "<code>autoStart: false</code>; a câmara só liga com <code>mindar-image-system.start()</code>, dentro do clique em <em>Começar</em>."],
                ["A pessoa não sabe o que acontece às imagens", "O texto diz que são analisadas no dispositivo e não são enviadas. Só é verdade se a página não fizer pedidos a terceiros (Parte 2)."],
                ["O som não toca no primeiro toque", "O clique em <em>Começar</em> já é um gesto: o contexto de áudio é retomado aí."],
                ["A câmara é recusada e o ecrã fica parado", "O evento <code>arError</code> mostra uma mensagem com o que fazer."],
                ["Quem não pode usar a câmara fica de fora", "Uma ligação para o cartaz e uma descrição do que a experiência mostra."],
                ["A pessoa olha para o ecrã e não para o espaço", "Um aviso curto para estar atenta ao que a rodeia."]]),
            F("ex4", "A página de entrada do Exemplo 4: título Um pavilhão sobre o cartaz, três parágrafos sobre a câmara, o processamento local e o som, um aviso sobre o espaço à volta e o botão Começar", 640, 480,
              "A entrada do Exemplo 4. A câmara ainda não está ligada."),
            V("Porque é que o arranque espera pelo evento renderstart quando a cena ainda não começou?",
              "Porque o sistema do MindAR só pode arrancar depois de a cena estar pronta. Se a pessoa carregar em Começar muito depressa, o arranque fica à espera desse evento em vez de falhar."),
        ], 20, cp=True),
    ])
    p2 = parte("avaliar", "Desempenho, pedidos a terceiros e acessibilidade, medidos e não adivinhados.", [
        seccao("sec2", "Parte 2", "Avaliar", "Três verificações que se fazem com o smartphone na mão e as ferramentas de programador abertas."),
        passo("desempenho", "2.1 · Medição", "Desempenho num smartphone real", [
            T(["Medida", "Meta", "Como medir"], [
                ["Tempo até à primeira imagem em RA", "Menos de 5 s", "O Exemplo 4 mostra-o no ecrã e na consola. Teste com rede móvel e com a cache limpa."],
                ["Fluidez", "Mais de 30 fotogramas por segundo", "Acrescente o atributo <code>stats</code> à <code>a-scene</code>: aparece um painel com os fps. Retire-o antes de publicar."],
                ["Peso total da página", "Abaixo de 10 MB", "Ferramentas de programador, separador <em>Network</em>, total transferido."]]),
            P("O que mais pesa nos exemplos são as bibliotecas (A-Frame com 1,3 MB e MindAR com 1,7 MB) e o alvo compilado (0,7 MB). O modelo e o som são quase nada. Num projeto real, costuma ser o contrário: um modelo com texturas grandes ultrapassa facilmente tudo o resto."),
            C("nota", "Se o conteúdo tremer, a documentação do MindAR indica dois parâmetros do filtro de estabilização, <code>filterMinCF</code> e <code>filterBeta</code>: baixá-los reduz o tremor, à custa de algum atraso quando o cartaz se move."),
            C("certo", "Registou as três medidas no seu smartphone, com a marca, o modelo e o navegador."),
        ], 30, cp=True),
        passo("terceiros", "2.2 · Verificação", "Nenhum pedido a terceiros", [
            L(["Abra a experiência publicada no Chrome do computador e as ferramentas de programador (F12), separador <em>Network</em>.",
               "Recarregue a página e carregue em <em>Começar</em>.",
               "Clique com o botão direito no cabeçalho da tabela e ative a coluna <em>Domain</em>.",
               "Confirme que todos os pedidos vão para o seu domínio (por exemplo <code>utilizador.github.io</code>)."], True),
            T(["Se aparecer…", "Vem de…", "Alternativa"], [
                ["cdn.jsdelivr.net, unpkg.com", "Bibliotecas carregadas de uma CDN", "Copiar os ficheiros para vendor/, como nos exemplos"],
                ["www.gstatic.com", "Descodificador Draco", "Usar --compress quantize ou copiar o descodificador (Módulo 3)"],
                ["cdn.aframe.io", "Tipo de letra do a-text", "Texto em HTML ou tipo de letra local"],
                ["fonts.googleapis.com", "Tipos de letra da página", "Tipos de letra locais ou os do sistema"],
                ["google-analytics.com e semelhantes", "Estatísticas", "Retirar, ou pedir consentimento antes, e dizê-lo na entrada"]]),
            C("aviso", "O alojamento também vê o endereço IP de quem visita: o GitHub, a Netlify ou o servidor da instituição. É inevitável, mas deve ser dito na política de privacidade da instituição que publica."),
            V("A página diz que as imagens não saem do dispositivo, mas carrega o A-Frame de cdn.jsdelivr.net. As imagens continuam no dispositivo?",
              "Sim, as imagens da câmara continuam a ser processadas localmente. Mas o pedido à CDN expõe o endereço IP e o momento da visita a um terceiro, por isso a página não pode dizer que não faz pedidos a outros sítios."),
        ], 25),
        passo("acessibilidade", "2.3 · Revisão", "Acessibilidade e segurança", [
            T(["Pergunta", "Se a resposta for não"], [
                ["Quem não pode usar a câmara tem acesso ao conteúdo?", "Descrição em texto, imagem ou vídeo do resultado, ou um visualizador 3D na própria página"],
                ["As instruções estão em texto e são anunciadas pelos leitores de ecrã?", "Mensagens HTML com role=\"status\" (Módulo 3, 3.4)"],
                ["A informação importante depende só do som ou só da cor?", "Repetir a informação por outro canal"],
                ["Há movimentos rápidos, intermitências ou rotações contínuas que possam incomodar?", "Abrandar, parar ao fim de algum tempo ou dar um botão para parar"],
                ["O texto do ecrã tem contraste suficiente sobre o vídeo?", "Fundo escuro semitransparente atrás do texto, como nos exemplos"],
                ["O alvo está num sítio seguro para ser apontado (não numa escada, não à beira da estrada)?", "Mudar o cartaz de sítio ou o tamanho"]]),
            C("nota", "As Diretrizes de Acessibilidade para o Conteúdo da Web (WCAG 2.2) aplicam-se à página de entrada e às mensagens. Para a parte 3D não há ainda uma norma fechada: o W3C reúne as necessidades conhecidas no documento <a href=\"https://www.w3.org/TR/xaur/\">XR Accessibility User Requirements</a>."),
        ], 25),
    ])
    p3 = parte("direitos", "As licenças do que fez, do que usou e do que a IA ajudou a fazer.", [
        seccao("sec3", "Parte 3", "Direitos e créditos", "Publicar é distribuir. Tudo o que vai na pasta tem de poder ir."),
        passo("licencas", "3.1 · Conceito", "Licenças: o que tem de verificar", [
            T(["Componente", "Pergunta", "Nos exemplos"], [
                ["Bibliotecas", "A licença permite redistribuir? Que aviso tem de acompanhar?", "A-Frame e MindAR: MIT. Os ficheiros LICENCA-*.txt vão em vendor/."],
                ["Modelos 3D", "Quem é o autor? A licença permite uso e alteração? Exige atribuição?", "Pavilhão criado para este recurso: CC BY-SA 4.0."],
                ["Imagem do alvo", "Tem direitos sobre a imagem? Se mostra uma obra de arte, tem autorização?", "Cartaz gerado para este recurso: CC BY-SA 4.0."],
                ["Sons", "Mesmas perguntas que para os modelos.", "Sino sintetizado para este recurso: CC BY-SA 4.0."],
                ["O seu código e os seus textos", "Que licença escolhe?", "Código: MIT. Textos: CC BY-SA 4.0."]]),
            C("aviso", "<strong>Património.</strong> Fotografar uma obra exposta não dá o direito de a usar como alvo numa publicação. Em obras com direitos de autor em vigor, é precisa autorização; em obras do domínio público, a fotografia pode ter direitos próprios. Pergunte à instituição que guarda a obra."),
            P("Para atribuir uma obra Creative Commons, indique o título, o autor, a fonte (com ligação), a licença (com ligação) e se a alterou. É a regra TASL das <a href=\"https://wiki.creativecommons.org/wiki/Recommended_practices_for_attribution\">boas práticas da Creative Commons</a>."),
        ], 20),
        passo("ia", "3.2 · Prática", "Declarar o uso de inteligência artificial", [
            P("Se usou ferramentas de IA generativa para escrever código, textos, imagens ou modelos, diga-o, com o mesmo cuidado com que cita uma fonte. Uma declaração útil responde a quatro perguntas:"),
            L(["Que ferramenta e que versão?", "Para que parte do trabalho?", "Como foi verificado o resultado?", "O que é inteiramente seu?"], True),
            CODIGO("Exemplo de declaração", "Uso de IA: usei um assistente de IA para gerar uma primeira versão do guião de interação\n(exemplo-3) e para rever o texto da página de entrada. Testei o código no Chrome para\nAndroid e no Safari em iOS e reescrevi as mensagens. A escolha do alvo, o modelo 3D e\na reflexão são inteiramente meus."),
            C("nota", "Confirme as regras da sua instituição: algumas exigem a declaração num sítio próprio ou proíbem a IA em certas tarefas."),
        ], 15),
    ])
    p4 = parte("projeto", "A pergunta de fundo e o projeto que fecha o recurso.", [
        seccao("sec4", "Parte 4", "Pensar e entregar", "Uma experiência de RA tecnicamente perfeita pode não acrescentar nada ao objeto em que se apoia."),
        passo("ancorar", "4.1 · Reflexão", "O que ganha por estar ancorada?", [
            P("Volte à pergunta do Módulo 1. Um vídeo no smartphone não precisa do cartaz; uma experiência de RA sim. Se o cartaz pudesse ser substituído por um botão “Ver vídeo” sem perda, a RA está a ser usada como efeito e não como meio."),
            T(["A ancoragem acrescenta quando…", "A ancoragem é decorativa quando…"], [
                ["o conteúdo virtual se relaciona com um ponto preciso do objeto (esta coluna, este motivo da tapeçaria)", "o conteúdo podia aparecer em qualquer sítio do ecrã"],
                ["mover o smartphone revela algo que um ângulo fixo esconde", "a pessoa vê sempre a mesma coisa, de frente"],
                ["o objeto físico continua a ser o centro da atenção", "o objeto serve só de interruptor e deixa de ser olhado"],
                ["o lugar onde o objeto está faz parte do significado", "a experiência seria igual em casa, com o cartaz no ecrã"]]),
            V("Uma tapeçaria num museu tem um alvo que abre um vídeo de dois minutos sobre a história da manufatura, a ocupar o ecrã todo. É um bom uso da RA?",
              "Dificilmente: o vídeo tapa a obra e podia abrir por um código QR. Seria mais forte sobrepor à própria tapeçaria, nos sítios certos, os pormenores que o vídeo explica, como a quadrícula do desenho, a origem de um motivo ou as cores originais desbotadas."),
        ], 30),
        passo("projeto-final", "Projeto final", "Uma experiência de RA na Web, publicada e documentada", [
            P("Junte os desafios dos Módulos 2 e 3 numa experiência completa, pensada para um contexto real (uma aula, uma exposição, uma embalagem, um cartaz cultural)."),
            T(["Entregável", "Conteúdo"], [
                ["1. Endereço público (HTTPS)", "A experiência a funcionar, com página de entrada"],
                ["2. Alvo para imprimir", "PDF ou PNG, com instruções e o endereço ou código QR"],
                ["3. Pasta do projeto", "Código, alvo, modelos, sons, licenças (ZIP ou repositório)"],
                ["4. Relatório curto (2 a 3 páginas)", "Contexto e público; o que ganha por estar ancorada; medições (tempo até à RA, fps, peso, dispositivo); verificação de pedidos a terceiros; revisão de acessibilidade; créditos e licenças; declaração de IA"],
                ["5. Vídeo de 30 a 60 segundos", "Gravação do ecrã do smartphone a usar a experiência"]]),
            T(["Critério", "Peso", "Muito bom"], [
                ["Funcionamento", "25 %", "O alvo é reconhecido depressa, o registo é estável, a interação responde sempre"],
                ["Pertinência da ancoragem", "25 %", "O conteúdo só faz sentido sobre aquele objeto e a reflexão mostra-o com argumentos"],
                ["Desempenho e publicação", "15 %", "Cumpre as metas e as medições estão documentadas"],
                ["Privacidade e acessibilidade", "20 %", "Nenhum pedido a terceiros, entrada com explicação, alternativa sem câmara"],
                ["Direitos e documentação", "15 %", "Todas as fontes e licenças identificadas; declaração de IA clara"]]),
            C("nota", "A rubrica completa, com os quatro níveis, está no guia do docente."),
        ], 150, cp=True),
    ])
    return {"titulo": TITULO, "partes": [p0, p1, p2, p3, p4]}


QUIZ = [
    {"p": "Para que serve autoStart: false no componente mindar-image?", "o": ["Para a cena carregar mais depressa", "Para a câmara só ligar quando o código chamar start(), por exemplo depois de um clique", "Para desligar o som", "Para funcionar sem alvo"], "c": 1,
     "r": "Permite explicar primeiro e pedir a câmara depois, num gesto da pessoa."},
    {"p": "Qual é a meta de tempo até à primeira imagem em RA num smartphone de gama média?", "o": ["Menos de 1 s", "Menos de 5 s", "Menos de 15 s", "Menos de 30 s"], "c": 1,
     "r": "Acima disso, uma parte do público desiste antes de ver o conteúdo."},
    {"p": "No separador Network aparece um pedido a www.gstatic.com. De onde vem, provavelmente?", "o": ["Do MindAR", "Do descodificador Draco que o A-Frame vai buscar", "Do GitHub Pages", "Do pedido de câmara"], "c": 1,
     "r": "O A-Frame vai buscar o descodificador Draco a gstatic.com quando o modelo usa essa compressão."},
    {"p": "Qual destas medidas dá acesso ao conteúdo a quem não pode usar a câmara?", "o": ["Aumentar o contraste", "Uma descrição ou imagem do resultado na página de entrada", "Usar som posicional", "Reduzir o tamanho do modelo"], "c": 1,
     "r": "A alternativa tem de existir sem câmara: texto, imagem, vídeo ou visualizador 3D."},
    {"p": "Fotografou uma pintura de um museu, de um autor vivo, para servir de alvo. O que falta?", "o": ["Nada, a fotografia é sua", "Autorização para usar a obra numa publicação", "Só a atribuição CC BY", "Compilar em alta resolução"], "c": 1,
     "r": "A fotografia não transfere os direitos sobre a obra fotografada."},
    {"p": "Quando é que a ancoragem ao objeto é só decorativa?", "o": ["Quando o modelo tem animação", "Quando o conteúdo podia aparecer em qualquer sítio do ecrã sem perder sentido", "Quando usa som", "Quando o alvo é um cartaz"], "c": 1,
     "r": "Se o objeto serve apenas de interruptor, um código QR com um vídeo faria o mesmo."},
]
