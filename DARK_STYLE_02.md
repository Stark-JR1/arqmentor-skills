# DARK-STYLE-02 — Biblical Cinematic Anime

> Versão 1.1 | 04/12/2026 | Projeto DARK — Ecos da Eternidade
> Aplicação inicial: Gideão e os 300 (Juízes 6–8).
> Status: referência estética aprovada pelo usuário; piloto e ficha de personagem pendentes.
> Complementa o DARK_PROTOCOLO_PRODUCAO.md; não substitui o DARK-STYLE-01.

## 1. Referência principal

Usar a imagem enviada pelo usuário em 02/12/2026: ilustração vertical de personagem masculino adulto, robusto, barbado, com vestes claras, grupo ao fundo e grande disco solar dourado. A referência determina a linguagem artística, não a identidade de Gideão nem os acontecimentos da narrativa. Preservar o desenho 2D, contornos orgânicos, sombras delimitadas, dobras dos tecidos e composição heroica. Não copiar ícones de interface, texto, personagens ou elementos narrativos sem necessidade.

## 2. Direção artística fixa

| Parâmetro | Configuração |
|---|---|
| Estilo | Biblical Cinematic Anime — Epic Golden Edition (nome complementar proposto) |
| Técnica | Anime cinematográfico 2D desenhado à mão, aparência ilustrada |
| Personagens | Adultos, expressivos, anatomia proporcional e silhuetas marcantes |
| Traços | Contornos orgânicos definidos, espessura variável |
| Sombras | Cel shading detalhado, com transições pictóricas seletivas |
| Cenários | Fundos pintados, profundidade atmosférica e escala monumental |
| Tecidos | Dobras detalhadas, texturas ilustradas, vestes antigas |
| Luz | Direcional, dourada nas cenas diurnas; fria e contrastante à noite |
| Atmosfera | Épica, histórica, reverente, suspense moderado |
| Composição | Cinematográfica, leitura clara em tela vertical |
| Exclusões | Fotorrealismo, render 3D, chibi, neon, armaduras medievais europeias, objetos modernos |

## 3. Paleta de referência

| Uso | HEX |
|---|---|
| Sombras quentes | `#30241D` |
| Couro | `#765039` |
| Terra | `#B68A54` |
| Areia | `#D9B77E` |
| Ouro | `#F5CD82` |
| Luz | `#FFF5D9` |
| Noite | `#111827` |
| Sombras noturnas | `#26364C` |
| Ambiente noturno | `#53647A` |
| Fogo | `#D97726` |
| Luz das tochas | `#FFC66D` |

Valores orientativos, não medidos da referência. Adaptar iluminação à hora e ao ambiente sem alterar a técnica artística. Não inserir um sol gigante ou brilho sobrenatural em todas as cenas.

## 4. Formato

- Shorts/Reels/TikTok: 9:16, resolução final alvo 1080 × 1920 px, PNG preferencial.
- Imagem sem bordas, legendas, marcas-d'água ou elementos de interface.
- Reservar espaço para legendas e interface na montagem, sem comprometer rostos e objetos importantes.
- Conferir dimensões reais; adaptar sem deformar. Para outros formatos, seguir o protocolo geral.

## 5. Prompt mestre (fixo)

```text
Biblical Cinematic Anime, epic historical 2D hand-drawn animation aesthetic,
mature heroic characters, expressive facial features, strong organic ink
outlines with varied line weight, detailed cel shading, richly painted
backgrounds, atmospheric depth, cinematic directional lighting, ancient
Israel historical clothing, monumental composition, rich earthy tones,
detailed fabric folds, consistent character proportions and design.
Match the supplied approved visual reference in drawing technique,
linework, shading and overall art direction. Adapt lighting to the scene.
Vertical 9:16, full-bleed composition, no text, no watermark, no UI,
no photorealism, no 3D rendering, no modern objects, no medieval armor.
```

Reutilizar a referência visual real quando a ferramenta permitir. Se não permitir, registrar a limitação. O prompt não garante consistência sozinho.

## 6. Construção dos cenários

Ambientes candidatos, não storyboard aprovado. Confirmar seleção e sequência com o roteiro antes de gerar.

| Ambiente | Base bíblica | Direção visual |
|---|---|---|
| Israel sob opressão | Juízes 6:1–6 | Campos, relevo seco, abrigos rochosos; atmosfera de escassez |
| Ofra e lagar | Juízes 6:11–24 | Lagar, trigo, carvalho; luz natural, composição intimista |
| Altar de Baal | Juízes 6:25–32 | Ambiente antigo, ação noturna, luz localizada |
| Fonte de Harode | Juízes 7:1–8 | Água, terreno rochoso, grupos de homens; planos amplos |
| Acampamento midianita | Juízes 7:9–15 | Vale, tendas, camelos, noite; escala e profundidade |
| Confronto noturno | Juízes 7:16–22 | Trombetas, cântaros e tochas; azul noturno e âmbar, tensão crescente |

Arquitetura, cores, tecidos e topografia específicos são reconstruções artísticas plausíveis, não detalhes revelados pelo texto. Evitar afirmar precisão arqueológica não verificada. Não confundir o lagar com uma eira. Não representar os 300 como espartanos. Não adicionar armas, criaturas, manifestações divinas ou ações que alterem o sentido bíblico.

## 7. Template de prompt por cena

```text
SCENE ID: [S001]
SCRIPT VERSION: [vNNN]
BIBLICAL SOURCE: [Juízes capítulo:versículos]
NARRATIVE EVENT: [acontecimento sustentado pelo texto]
ENVIRONMENT: [local, terreno, arquitetura, objetos]
CHARACTERS: [IDs e referências aprovadas, ou nenhum]
ACTION: [ação exata]
TIME AND LIGHTING: [hora, luz, paleta]
CAMERA: [plano, ângulo, composição]
DEPTH: [primeiro plano, plano médio, fundo]
MOTION INTENT: [zoom, panorâmica, parallax ou estático]
CONTINUITY: [vestes, objetos, direção da luz, cena anterior]
STYLE: [inserir prompt mestre DARK-STYLE-02 integral]
```

Preparar camadas visualmente distinguíveis para movimento posterior; não gerar camadas extras automaticamente. Efeitos de poeira, fogo e vento são opcionais, subordinados à narrativa. Não pressupor que o motor de montagem já suporta todos os efeitos.

## 8. Continuidade e planejamento visual

- Definir ficha de Gideão e referências dos personagens recorrentes antes do lote completo. Rosto, cabelo, barba e proporções ficam fixos após aprovação; vestes variam apenas com justificativa narrativa.
- Aprovar um piloto no estilo selecionado. Não trocar para realismo, graphic novel ou 3D entre cenas.
- Não existe cota interna para imagens geradas ou utilizadas no vídeo final. Definir a quantidade pelo storyboard, ritmo e qualidade; corrigir ou gerar novas imagens quando necessário. A capa é um ativo separado. Restrições reais da ferramenta devem ser informadas à parte.
- Registrar ID, versão, prompt, referência, fonte bíblica, dimensões, status e contagem no manifesto. Preservar versões válidas.

## 9. Gate ITACHI — antes de aceitar uma imagem

- [ ] Corresponde ao acontecimento e à fonte bíblica.
- [ ] Mantém a técnica 2D, traços e sombreamento da referência.
- [ ] Personagens e objetos recorrentes permanecem consistentes.
- [ ] Ambiente e vestes são compatíveis com a narrativa.
- [ ] Anatomia, mãos, objetos e perspectiva sem defeitos relevantes.
- [ ] Iluminação coerente; legibilidade vertical e área segura preservadas.
- [ ] Sem textos, marcas, interface ou elementos modernos.
- [ ] Arquivo real inspecionado, dimensões conferidas e manifesto atualizado.
- [ ] A seleção cobre o roteiro e atende aos critérios de qualidade, sem cota numérica.

## 10. Estado e decisões

Estilo e imagem de referência: aprovados pelo usuário. Identificador DARK-STYLE-02, subtítulo Epic Golden Edition, paleta HEX e ambientes candidatos: propostas operacionais. Roteiro final, ficha de Gideão, storyboard e piloto: pendentes de confirmação. Nenhuma imagem nova foi gerada para elaborar este documento. A referência original deve ser preservada junto aos arquivos do projeto; este Markdown não incorpora a imagem. Não houve alteração no GitHub, Notion ou Obsidian durante a elaboração original; este documento foi posteriormente publicado no GitHub para consultas futuras.

Histórico v1.1 (04/12/2026): revoga o teto interno de imagens conforme decisão expressa do usuário; mantém a direção artística e os controles de qualidade.
