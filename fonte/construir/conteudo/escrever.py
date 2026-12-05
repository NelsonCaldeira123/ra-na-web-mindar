"""Escreve os dados do REA (dados/*.json) a partir dos módulos em Python desta pasta.

Uso: python3 construir/conteudo/escrever.py
"""
import json
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import m1, m2, m3, m4  # noqa: E402

DADOS = AQUI.parents[1] / "dados"
DADOS.mkdir(exist_ok=True)

CURSO = {
    "titulo": "Realidade aumentada na Web com MindAR",
    "curto": "RA na Web",
    "subtitulo": "Do cartaz impresso ao smartphone, sem instalar nada",
    "descricao": "Quatro módulos para criar experiências de realidade aumentada que abrem no navegador do smartphone a partir de um cartaz: os conceitos, o primeiro alvo, modelos 3D com animação e interação, e a publicação com cuidado pelo desempenho, pela privacidade, pela acessibilidade e pelos direitos de autor.",
    "versao": "1.0.1",
    "ano": "2026",
    "doi": "10.5281/zenodo.24867788",
    "doi_v1_0": "10.5281/zenodo.24867789",
    "doi_conceito": "10.5281/zenodo.24867788",
    "site": "https://nelsoncaldeira123.github.io/ra-na-web-mindar/",
    "repositorio": "https://github.com/NelsonCaldeira123/ra-na-web-mindar",
    "autores": [
        {"nome": "Nelson Caldeira", "apelido": "Caldeira", "iniciais": "N.", "orcid": "0009-0009-3788-9943"},
        {"nome": "Armando Almeida", "apelido": "Almeida", "iniciais": "A.", "orcid": "0009-0009-4624-344X"},
        {"nome": "Lara Rocha", "apelido": "Rocha", "iniciais": "L."},
    ],
    "origem": "Microcredencial em realidade expandida na Web (WebXR com MindAR), concebida no Mestrado em Inovação Pedagógica em Ambientes Digitais da Universidade de Portalegre",
    "modulos": [
        {"id": "modulo1", "num": "1", "ficheiro": "modulo-1.html", "titulo": m1.TITULO,
         "duracao": "cerca de 4 h", "tipo": "Teórico-analítico",
         "precisa": ["Navegador", "Smartphone para os exercícios"],
         "resumo": "O contínuo realidade-virtualidade, os critérios de Azuma, a Web imersiva e os seus modos, e a segurança e a privacidade da câmara no navegador."},
        {"id": "modulo2", "num": "2", "ficheiro": "modulo-2.html", "titulo": m2.TITULO,
         "duracao": "cerca de 4 h", "tipo": "Prático",
         "precisa": ["Editor de texto", "Python 3 ou Live Server", "Webcam e smartphone", "Conta GitHub"],
         "resumo": "Escolher e compilar um alvo, ler uma cena mínima linha a linha, testá-la com a webcam e publicá-la por HTTPS para o smartphone."},
        {"id": "modulo3", "num": "3", "ficheiro": "modulo-3.html", "titulo": m3.TITULO,
         "duracao": "cerca de 5 h", "tipo": "Prático",
         "precisa": ["O resultado do Módulo 2", "Um modelo glTF", "Node.js (opcional)"],
         "resumo": "Modelos glTF com a escala e a orientação certas, o componente animation e as suas armadilhas, o toque e o som."},
        {"id": "modulo4", "num": "4", "ficheiro": "modulo-4.html", "titulo": m4.TITULO,
         "duracao": "cerca de 5 h", "tipo": "Projeto",
         "precisa": ["O resultado do Módulo 3", "Smartphone", "Ferramentas de programador"],
         "resumo": "Página de entrada e consentimento, medições de desempenho, pedidos a terceiros, acessibilidade, licenças e declaração de IA, e o projeto final."},
    ],
}

GLOSSARIO = [
    ["A-Frame", "Biblioteca de código aberto (licença MIT) que permite descrever cenas 3D e de realidade expandida com elementos HTML, como a-scene, a-entity ou a-box. Assenta no three.js."],
    ["Alvo (image target)", "Imagem plana que o sistema de rastreio reconhece no vídeo da câmara e à qual o conteúdo virtual fica preso."],
    ["Componente (A-Frame)", "Atributo que acrescenta um comportamento ou uma propriedade a uma entidade: position, gltf-model, animation, sound, mindar-image-target."],
    ["Contexto seguro", "Página servida por HTTPS ou a partir de localhost. Só num contexto seguro o navegador dá acesso à câmara e aos sensores."],
    ["Contínuo realidade-virtualidade", "Espectro proposto por Milgram e Kishino (1994) entre o ambiente real e o ambiente totalmente virtual; o meio é a realidade mista."],
    ["Critérios de Azuma", "As três condições de Azuma (1997) para um sistema de realidade aumentada: combina o real e o virtual, é interativo em tempo real e tem registo 3D."],
    ["CDN", "Rede de distribuição de conteúdos: servidores de terceiros de onde muitas páginas carregam bibliotecas. Cada pedido expõe o endereço IP de quem visita."],
    ["Draco", "Método de compressão de geometria para glTF. Exige um descodificador no navegador, que o A-Frame vai buscar por omissão a gstatic.com."],
    ["Entidade (a-entity)", "O elemento genérico do A-Frame. Sozinha não faz nada; os componentes dão-lhe forma, posição e comportamento."],
    ["Evento targetFound e targetLost", "Eventos que o MindAR emite no elemento do alvo quando o encontra e quando o perde no vídeo da câmara."],
    ["Ficheiro .mind", "Ficheiro com os pontos característicos de uma ou mais imagens-alvo, calculados pelo compilador do MindAR."],
    ["fps", "Fotogramas por segundo: quantas imagens a cena desenha por segundo. A meta, num smartphone de gama média, é mais de 30."],
    ["getUserMedia", "Função do navegador que pede acesso à câmara e ao microfone. É a base da WebAR por visão computacional."],
    ["GitHub Pages", "Serviço gratuito que publica uma pasta de um repositório do GitHub como sítio web com HTTPS."],
    ["glTF e GLB", "Formato aberto do Khronos Group para modelos 3D na Web. O .glb é a versão binária, num único ficheiro."],
    ["HTTPS", "HTTP cifrado. Obrigatório para usar a câmara fora de localhost."],
    ["MindAR", "Biblioteca de código aberto (licença MIT) para realidade aumentada na Web com rastreio de imagem e de rosto, que corre no navegador."],
    ["PBR", "Physically Based Rendering: materiais descritos por propriedades físicas (cor de base, rugosidade, metal), usados no glTF."],
    ["Pedido a terceiros", "Qualquer pedido que a página faz a um domínio que não é o seu (bibliotecas, tipos de letra, estatísticas)."],
    ["Pontos característicos", "Pormenores de uma imagem (cantos, cruzamentos, manchas de contraste) que se mantêm reconhecíveis com outra luz, distância ou ângulo."],
    ["Política de reprodução automática", "Regra dos navegadores que impede uma página de emitir som antes de a pessoa interagir com ela."],
    ["Presença local", "Sensação de que o conteúdo virtual está no espaço físico onde a pessoa se encontra; característica da realidade aumentada segundo Rauschnabel et al. (2022)."],
    ["Quantização", "Compressão que guarda as coordenadas de um modelo com menos precisão. O three.js lê-a sem descodificador (KHR_mesh_quantization)."],
    ["Raycaster", "Componente que lança um raio na cena para saber em que objeto se tocou ou para onde se aponta."],
    ["Realidade aumentada (RA)", "Experiência em que objetos virtuais se juntam ao mundo físico, em tempo real e alinhados com ele."],
    ["Realidade mista (RM)", "No contínuo de Milgram e Kishino, tudo o que fica entre o real e o virtual. Skarbez et al. (2021) defendem que toda a realidade mediada é mista."],
    ["Realidade virtual (RV)", "Experiência num ambiente inteiramente sintético, que substitui o ambiente físico."],
    ["Registo 3D", "Alinhamento do conteúdo virtual com o espaço físico, que se mantém quando a câmara se move."],
    ["Telepresença", "Sensação de estar noutro lugar, característica da realidade virtual segundo Rauschnabel et al. (2022)."],
    ["Virtualidade aumentada (VA)", "Ambiente sintético onde entram elementos reais, como o vídeo das mãos de quem usa."],
    ["WebAR", "Realidade aumentada que corre no navegador. Neste recurso, por visão computacional (MindAR) e não pela WebXR Device API."],
    ["WebXR Device API", "Norma do W3C que dá às páginas acesso a visores e ao rastreio de realidade aumentada do sistema. Não é suportada pelo Safari em iOS."],
    ["XR", "Termo que abrange a realidade aumentada, a virtual e a mista. Rauschnabel et al. (2022) leem o X como variável e não como extended."],
]


def main():
    (DADOS / "curso.json").write_text(json.dumps(CURSO, ensure_ascii=False, indent=1), encoding="utf-8")
    quiz = {}
    for mod, m in zip(CURSO["modulos"], (m1, m2, m3, m4)):
        (DADOS / (mod["id"] + ".json")).write_text(json.dumps(m.modelo(), ensure_ascii=False, indent=1), encoding="utf-8")
        quiz[mod["id"]] = m.QUIZ
    (DADOS / "quiz.json").write_text(json.dumps(quiz, ensure_ascii=False, indent=1), encoding="utf-8")
    (DADOS / "glossario.json").write_text(json.dumps(GLOSSARIO, ensure_ascii=False, indent=1), encoding="utf-8")
    print("dados escritos:", ", ".join(sorted(f.name for f in DADOS.glob("*.json"))))


if __name__ == "__main__":
    main()
