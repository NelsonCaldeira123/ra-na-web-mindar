# Realidade aumentada na Web com MindAR: do cartaz impresso ao smartphone, sem instalar nada

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24867788.svg)](https://doi.org/10.5281/zenodo.24867788)

![Realidade aumentada na Web com MindAR: do cartaz impresso ao smartphone, sem instalar nada](media/capa-rea-v2.jpg)

**Ver em linha:** https://nelsoncaldeira123.github.io/ra-na-web-mindar/

Recurso educativo aberto (REA) com quatro módulos sobre realidade aumentada na Web: experiências que abrem no navegador do smartphone a partir de um cartaz, sem instalar nenhuma aplicação, feitas com A-Frame e MindAR.

- **Autores:** Nelson Caldeira, Armando Almeida, Lara Rocha
- **Versão:** 1.0.1 (2026)
- **Língua:** português (Portugal)
- **Licenças:** textos, esquemas, cartaz, modelo e som em CC BY-SA 4.0; código em MIT (ver `LICENCA.md`)
- **Zenodo:** https://doi.org/10.5281/zenodo.24867788 (todas as versões; abre sempre a mais recente)
- **Repositório:** https://github.com/NelsonCaldeira123/ra-na-web-mindar

## Como usar

Descomprima a pasta e abra `index.html` num navegador. Para ler o recurso não precisa de internet nem de instalar nada.

Os exemplos **têm de ser abertos através de um servidor**, porque o navegador bloqueia o carregamento do alvo e dos modelos quando a página é aberta com duplo clique, e porque a câmara exige HTTPS fora de `localhost`: no computador, na pasta do recurso, `python -m http.server 8000` e depois `http://localhost:8000/exemplos/`; no smartphone, publique a pasta num alojamento com HTTPS (o Módulo 2 explica como, com o GitHub Pages).

Para uma plataforma como o Moodle, use o pacote `_SCORM12.zip` (SCORM 1.2).

## Os módulos

- **Módulo 1 · Fundamentos da realidade expandida na Web** (teórico-analítico, cerca de 5 h 30): O contínuo realidade-virtualidade, os critérios de Azuma, a Web imersiva e os seus modos, e a segurança e a privacidade da câmara no navegador.
- **Módulo 2 · O primeiro cartaz aumentado** (prático, cerca de 3 h 45): Escolher e compilar um alvo, ler uma cena mínima linha a linha, testá-la com a webcam e publicá-la por HTTPS para o smartphone.
- **Módulo 3 · Modelos 3D, animação e interação** (prático, cerca de 4 h 45): Modelos glTF com a escala e a orientação certas, o componente animation e as suas armadilhas, o toque e o som.
- **Módulo 4 · Publicar, avaliar e pensar a experiência** (projeto, cerca de 5 h 45): Página de entrada e consentimento, medições de desempenho, pedidos a terceiros, acessibilidade, licenças e declaração de IA, e o projeto final.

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

Caldeira, N., Almeida, A., & Rocha, L. (2026). *Realidade aumentada na Web com MindAR: do cartaz impresso ao smartphone, sem instalar nada* (Versão 1.0.1) [Recurso educativo aberto]. Zenodo. <a href="https://doi.org/10.5281/zenodo.24867788">https://doi.org/10.5281/zenodo.24867788</a>
