# DARK — Protocolo de produção audiovisual

> Versão 1.5 | 10/12/2026 | Status: padrão operacional do projeto Dark | Idioma padrão: PT-BR
> Aplicação: vídeos de canais dark, narrativas bíblicas, HQs e outros nichos informativos.
> Objetivo: reduzir alucinações, inconsistências visuais, retrabalho e riscos de publicação.

## 1. Instrução permanente para a IA

Leia este arquivo integralmente antes de iniciar, continuar, revisar ou concluir qualquer vídeo do projeto. Trate-o como padrão operacional, respeitando as instruções específicas do usuário e as limitações das ferramentas disponíveis. Não trate exemplos, sugestões ou dados pendentes como fatos aprovados.

**Regra central: pesquisar → planejar → executar → verificar → entregar. Produzir não significa concluir.**

- **DEVE:** preservar o conteúdo aprovado, consultar fontes, manter rastreabilidade e validar a própria entrega.
- **NÃO DEVE:** inventar fatos, referências, arquivos, imagens produzidas, IDs do Canva, licenças, resultados de verificações ou aprovações.
- **PODE:** tomar decisões pequenas, reversíveis e compatíveis com o briefing, registrando-as sem interromper o fluxo.
- **DEVE BLOQUEAR:** mudanças relevantes de tema, cânone, identidade visual, duração contratada, direitos de uso ou publicação quando não houver autorização ou evidência suficiente. Continuar tarefas independentes que não dependam do bloqueio.
- Não repetir perguntas já respondidas. Não pedir aprovação individual para cada imagem. Não gerar materiais fora da etapa solicitada sem necessidade.
- Se a solicitação for executar o vídeo completo, avançar pelas etapas internas automaticamente; pedir decisão humana somente quando material ou expressamente exigida. Publicar externamente exige autorização explícita.
- Se o usuário pedir apenas uma etapa, entregar essa etapa completa, sem prometer trabalho posterior.
- Antes de agir, inspecionar anexos, referências, última versão do projeto e decisões registradas. Não afirmar ter lido material indisponível.
- Se uma ferramenta falhar, registrar o erro e mudar de estratégia; no máximo uma repetição justificável para falha transitória. Não repetir geração indiscriminadamente, especialmente quando consumir créditos.

## 2. Modos de operação

| Modo | Responsabilidade | Saída obrigatória |
|---|---|---|
| AIZEN — Planejamento | Definir escopo, fontes, roteiro, identidade e storyboard | Briefing e roteiro verificáveis |
| SUKUNA — Execução | Produzir imagens, áudio, edição e corrigir falhas localizadas | Materiais versionados e associados às cenas |
| ITACHI — Validação | Conferir conteúdo, continuidade, qualidade, direitos e exportação | Checklist, evidências e pendências |

A estrutura segue os princípios de preservação, inspeção e validação do [ArqMentor Skills](https://github.com/Stark-JR1/arqmentor-skills). SUKUNA é formalizado como skill transversal [sukuna-execution](.agents/skills/sukuna-execution/SKILL.md), aplicada com as skills de domínio e as regras específicas deste protocolo; não substitui AIZEN nem ITACHI.

## 3. Pipeline obrigatório

| Etapa | Entregável | Critério para avançar |
|---|---|---|
| 00 — Contexto | Briefing + ficha de projeto | Objetivo, nicho e formato definidos |
| 01 — Pesquisa | Registro de fontes e fatos | Afirmações centrais sustentadas |
| 02 — Roteiro | Texto narrável e revisado | Coerência, originalidade e fidelidade |
| 03 — Direção visual | Fichas de personagens, ambientes e estilo | Identidade de referência estabelecida |
| 04 — Storyboard | Mapa de cenas e ativos | Roteiro coberto, sequência e duração coerentes |
| 05 — Imagens | Imagens finais por ID | Inspeção visual individual e continuidade |
| 06 — Áudio | Narração, música e efeitos | Texto fiel, pronúncia e direitos verificados |
| 07 — Montagem | Projeto editável + prévia | Áudio, imagens, legendas e cortes sincronizados |
| 08 — Revisão | Relatório ITACHI | Sem falhas bloqueantes |
| 09 — Exportação | Vídeo final + thumbnail + metadados | Arquivos reais, reproduzíveis e conferidos |
| 10 — Encerramento | Manifesto e pacote de entrega | Materiais e versões identificáveis; publicação separada |
| 11 — Pós-publicação (quando autorizado) | Métricas e aprendizados | Dados reais, período e hipóteses registrados |

Os critérios de passagem são controles internos, não pedidos obrigatórios de aprovação humana. Uma etapa bloqueada não pode ser marcada como concluída. Etapas independentes podem avançar em paralelo quando suas dependências estiverem estáveis.

## 4. Fonte única de verdade e retomada

Manter por vídeo uma ficha de produção (`PROJECT_STATE.md`) e um manifesto de ativos (`assets.csv` ou equivalente). Se não houver acesso a arquivos persistentes, entregar o estado atualizado na resposta para que possa ser salvo. Não depender exclusivamente do histórico do chat.

### 4.1 Ficha de produção (copiar para cada vídeo)

```yaml
project_id: DARK-0001
canal: PENDENTE
nicho: PENDENTE
titulo_trabalho: PENDENTE
objetivo: PENDENTE
publico: PENDENTE
plataforma: YouTube
formato: PENDENTE
perfil_publicacao: PENDENTE
resolucao_alvo_px: PENDENTE
areas_seguras: PENDENTE
idioma: pt-BR
duracao_alvo_s: PENDENTE
proporcao: PENDENTE
estilo_visual: PENDENTE
versao_roteiro: null
versao_storyboard: null
versao_direcao_visual: null
canva_design_id: null
canva_edit_url: null
etapa_atual: 00
status: PLANEJADO
limite_imagens_geradas: null
imagens_geradas: 0
cenas_aprovadas: []
pendencias: []
decisoes: []
proxima_acao: PENDENTE
```

Na ficha, `limite_imagens_geradas: null` significa ausência de cota interna de geração ou de uso final. `imagens_geradas` é apenas um contador de rastreabilidade, não uma condição de avanço, bloqueio ou validação. Não interpretar cotas antigas como regras vigentes; limitações reais da ferramenta ou do serviço devem ser registradas separadamente, conforme a seção 9.0.

Estados: `PLANEJADO`, `EM_EXECUCAO`, `GERADO`, `EM_REVISAO`, `VALIDADO`, `APROVADO_USUARIO`, `BLOQUEADO`, `INVALIDADO`, `EXPORTADO`, `CONCLUIDO`, `PUBLICADO`. A aprovação humana só existe quando explicitamente concedida; validação interna não equivale a aprovação humana. `CONCLUIDO` não implica `PUBLICADO`.

Ao retomar, ler o estado mais recente, verificar os arquivos/IDs existentes, identificar o que foi validado e continuar da primeira pendência aplicável. Não reiniciar o projeto. Atualizar a ficha após mudanças relevantes.

### 4.2 Mudanças e dependências

- Congelar a versão do roteiro e da direção visual antes de gerar o lote completo. Congelar significa estabelecer a referência de trabalho, não impedir revisão posterior.
- Uma correção localizada invalida somente o ativo afetado e seus dependentes (por exemplo, imagem S003 → montagem S003 → nova exportação).
- Mudança de personagem pode afetar todas as cenas em que ele aparece. Mudança de roteiro pode afetar áudio, legendas, timings e edição. Listar os impactos antes de executar.
- Nunca sobrescrever o último material válido. Criar nova versão e marcar a anterior como substituída no manifesto.
- Preservar originais, prompts, referências, licenças e decisões; não apagar materiais sem autorização.

## 5. AIZEN — Pesquisa e controle de fatos

### 5.1 Briefing mínimo

Definir tema, objetivo, público, plataforma, formato, duração, tom, limites editoriais, fontes disponíveis, tipo de narração e referências visuais. Usar definições já fornecidas pelo usuário. Onde não houver decisão material, aplicar o padrão seguro e sinalizar a hipótese.

### 5.2 Evidências

- Priorizar fontes primárias: obra original, edição específica, editora, texto bíblico identificado, documentação oficial e declarações verificáveis.
- Usar fontes secundárias confiáveis para contexto. Para afirmações controversas ou não explícitas na obra, buscar corroboração independente quando possível.
- Não tratar resumo de fã, outro canal, resposta de IA ou resultado de busca isolado como prova conclusiva.
- Verificar o conteúdo efetivamente acessado, não apenas o título ou o link. Não inventar páginas, edição, capítulos, versículos, falas ou datas.
- Diferenciar `CONFIRMADO`, `INTERPRETACAO`, `RECONSTRUCAO_ARTISTICA` e `NAO_VERIFICADO`. O último não entra no roteiro como fato.
- Se fontes divergirem, registrar a divergência e atribuir interpretações. Se a informação for central e não verificável, bloquear a afirmação ou reformular o escopo.

Registro mínimo (`sources.md`):

| ID | Afirmação | Fonte / edição | Localizador verificável | Classificação | Decisão |
|---|---|---|---|---|---|
| F001 | [afirmação] | [URL ou obra] | [página/capítulo/versículo] | PENDENTE | Verificar antes de narrar |

Registrar data de consulta para fontes online. Quando a fonte original não estiver disponível, não alegar que ela foi conferida; usar fontes acessíveis identificadas e explicitar limitações.

### 5.3 Regras para canal bíblico

- Identificar livro, capítulo, versículo e tradução quando aplicável. Verificar os direitos da tradução usada; o caráter antigo do texto não torna automaticamente toda tradução moderna livre.
- Distinguir texto bíblico, tradição religiosa, interpretação teológica e evidência histórica/arqueológica.
- Não atribuir diálogos, motivações, números, datas ou detalhes físicos não documentados à Escritura.
- Vestuário, arquitetura, objetos, geografia e iluminação devem respeitar o contexto conhecido. Incertezas visuais podem ser tratadas como reconstrução artística, nunca como comprovação histórica.
- Evitar anacronismos não intencionais e apresentar divergências relevantes de leitura sem inventar consenso.

### 5.4 Regras para canal de HQs

- Identificar editora, título, volume/série, edição, autores, arco e universo/continuidade quando relevantes e verificáveis.
- Não misturar versões cinematográficas, reboots, universos alternativos ou adaptações com a HQ analisada.
- Priorizar resumo com palavras próprias, comentário, interpretação e análise editorial. Não reproduzir a obra integralmente, nem converter a sequência de quadros em substituto de leitura.
- Imagem gerada não é um painel oficial; não apresentá-la como evidência de acontecimento ou material autêntico da editora.
- Se a HQ não estiver acessível, não inventar a história, cenas ou numeração de páginas. Delimitar o que pode ser comprovado.

## 6. AIZEN — Roteiro

- Organizar gancho, contexto, desenvolvimento, resolução e fechamento/CTA pertinente. Gancho deve corresponder ao conteúdo; sem afirmação falsa para gerar cliques.
- Escrever em português natural, com frases narráveis, clareza, ritmo e transições. Evitar repetição, enchimento e introduções genéricas.
- Separar texto falado, notas de edição, marcações de pausa, pronúncia e referências. Não narrar instruções de bastidor.
- Elaborar conteúdo original para cada vídeo; padronizar processo e identidade, não repetir narrativas mecanicamente.
- Vincular afirmações relevantes a IDs de fontes no roteiro técnico. A versão limpa de narração não precisa conter os IDs falados.
- Estimar duração inicialmente por leitura; usar como referência flexível 120–150 palavras/minuto em PT-BR. Medir duração real do áudio e atualizar o storyboard. Não afirmar duração medida sem medir.
- Revisar ortografia, nomes próprios, coerência temporal, fidelidade às fontes, spoilers e sensibilidade ao público.

## 7. AIZEN — Bíblia visual (referência de continuidade)

Criar a referência antes do lote de imagens. Não confundir bíblia visual (documento de produção) com fonte religiosa.

### 7.1 Ficha de estilo

```yaml
style_id: STYLE-01
estetica: PENDENTE
paleta: PENDENTE
contraste: PENDENTE
luz: PENDENTE
textura: PENDENTE
tratamento_camera: PENDENTE
periodo_e_ambiente: PENDENTE
proporcao: PENDENTE
restricoes: [sem texto involuntario, sem marcas-dagua]
referencias_autorizadas: []
```

### 7.2 Ficha de personagem

```yaml
character_id: CHAR-01
nome: PENDENTE
papel: PENDENTE
aparencia_constante: PENDENTE
faixa_etaria_aparente: PENDENTE
rosto_cabelo_barba: PENDENTE
vestuario_e_cores: PENDENTE
acessorios: PENDENTE
referencia_visual_id: null
variacoes_permitidas: []
variacoes_proibidas: []
estado_por_cena: PENDENTE
origem_dos_detalhes: PENDENTE
```

Definir também ambientes (`LOC-01`), objetos recorrentes (`PROP-01`), direções de luz, período, posição espacial, e mudanças previstas de roupa, ferimentos ou passagem do tempo. Usar referências legítimas e registrar quais traços são interpretação artística.

Gerar ou selecionar uma imagem-mestra por personagem recorrente quando viável. Validar o piloto antes de gerar o lote. Reutilizar a referência visual real quando a ferramenta suportar; prompts iguais e seeds não garantem consistência. Se a ferramenta não aceitar referência, registrar a limitação e comparar manualmente cada resultado à ficha.

## 8. AIZEN — Storyboard e contrato das cenas

Cada cena tem ID estável, objetivo narrativo, texto de narração, intervalo de tempo, personagens, ambiente, imagem necessária, movimento/edição, fonte factual, situação de direitos e status. Não trocar IDs ao inserir uma cena; criar novo ID e atualizar a ordem.

| Cena | Início–fim | Narração / função | Ativo | Continuidade | Fonte | Status |
|---|---|---|---|---|---|---|
| S001 | 00:00–00:05 (exemplo) | [gancho] | IMG-S001-A | CHAR-01 / LOC-01 | F001 | PLANEJADO |
| S002 | 00:05–00:10 (exemplo) | [contexto] | IMG-S002-A | CHAR-01 / LOC-01 | F002 | PLANEJADO |

- Intervalos contíguos, salvo sobreposição intencional documentada. A soma da timeline deve corresponder ao vídeo, considerando transições.
- Cada imagem deve comunicar o trecho narrado e ter função; evitar imagens genéricas apenas para preencher tempo.
- Registrar enquadramento, emoção, ação principal, direção do olhar, posição dos personagens, área livre para legendas e movimento previsto.
- Duração por imagem depende da narração e do ritmo; não impor um número fixo de imagens por minuto.
- Conferir cobertura integral do roteiro antes de gerar ativos; manter exemplos separados de cenas efetivas. Planejar as imagens conforme a necessidade narrativa, sem cota numérica.

## 9. SUKUNA — Geração e revisão de imagens

### 9.0 Planejamento visual sem limite numérico

- Não há limite interno fixo de imagens geradas nem de imagens utilizadas no vídeo final. A quantidade é definida pela narrativa, pelo ritmo, pela continuidade e pela qualidade visual.
- Gerar, corrigir, substituir e reaproveitar ativos conforme necessário. Não interromper correções nem comprometer a qualidade para cumprir uma cota. Limitações reais da ferramenta ou do serviço devem ser informadas separadamente.
- Registrar os ativos e suas versões no manifesto para rastreabilidade; não usar a contagem como trava de produção. Tratar a capa como ativo editorial separado.

### 9.1 Prompt padrão

Antes de gerar, aplicar a matriz obrigatória da seção 13.1 e registrar o perfil da publicação. Nunca iniciar lote com proporção indefinida.

Usar um bloco fixo (identidade e estilo) e um bloco variável (cena). Não depender de expressões como “o mesmo personagem de antes” sem referência ou descrição completa.

```text
ID: IMG-S001-A | Cena: S001 | Versão: v001
REFERÊNCIAS: STYLE-01, CHAR-01, LOC-01 + IDs/arquivos reais quando suportado
ESTILO FIXO: [estética, paleta, luz, textura, período]
PERSONAGEM: [descrição completa da ficha aprovada]
CENA: [ação principal, local, momento e emoção]
COMPOSIÇÃO: [plano, ângulo, posição, profundidade, área livre para legenda]
CONTINUIDADE: [trajes, acessórios, estado físico, posição e direção do olhar]
FORMATO: [proporção definida, resolução alvo]
RESTRIÇÕES: sem duplicação de personagens, anatomia incoerente, objetos anacrônicos,
            texto involuntário, logotipos ou marcas-d'água indevidas.
```

- Escrever prompts no idioma e sintaxe adequados à ferramenta; não alterar sentido factual ao traduzir. Usar parâmetros negativos apenas quando suportados.
- Gerar um piloto representativo; validar antes de produção em lote. Em seguida trabalhar por lotes pequenos e inspecionar cada saída, inclusive as de ferramentas que devolvem múltiplas opções.
- Não declarar sucesso apenas porque um prompt foi entregue, uma tarefa foi iniciada ou um ID de job retornou. Confirmar saída disponível e visualmente verificável.
- Não pedir geração redundante de ativos existentes e adequados. Diferenciar imagem-mestra, variações, alternativas e ativo final.
- Quando o usuário solicitar correção localizada, manter imagem de referência, elementos aprovados e enquadramento; corrigir apenas o erro. Se a ferramenta não preservar o restante, comparar a nova saída e informar diferenças materiais.
- Não remover marcas-d'água ou avisos de direitos para contornar licenças. Trocar por ativo autorizado.

### 9.2 Gate de imagem (cada ativo)

- [ ] Imagem existe, abre e corresponde ao ID e à cena.
- [ ] Enquadramento, proporção e resolução reais foram verificados conforme o perfil da seção 13.1; quando houver adaptação, validar também a versão final.
- [ ] Rosto, cabelo, roupa, acessórios, idade aparente e estado do personagem correspondem à ficha.
- [ ] Ambiente, período, objetos, iluminação e continuidade espacial coerentes.
- [ ] Anatomia, mãos, olhos, perspectiva, sombras e objetos sem defeitos relevantes.
- [ ] Sem personagens extras ou elementos que contradigam o roteiro.
- [ ] Área segura para cortes e legendas; legibilidade em tamanho de celular.
- [ ] Origem, direitos e uso pretendido registrados.
- [ ] Comparação com imagens imediatamente anterior e posterior, quando disponíveis.

Resultado: `PASSOU`, `CORRIGIR` ou `NAO_VERIFICAVEL`. Se houver falha relevante, corrigir antes de usar. Não marcar uma imagem como validada se não foi possível visualizá-la. Revisão automatizada de pixels e dimensões não substitui inspeção visual.

## 10. Direitos autorais, IA e originalidade

Esta seção é uma política interna conservadora, não garantia jurídica. Validar a legislação aplicável, termos da ferramenta e licença específica antes da publicação.

- Priorizar material próprio, licenciado para o uso pretendido ou de domínio público comprovado. Confirmar autorização para uso comercial/monetização, edição e distribuição, quando aplicável.
- Para HQs, usar somente trechos visuais efetivamente necessários à crítica, explicação ou análise, mediante autorização ou fundamento legal avaliado. Vincular cada painel ao comentário correspondente. Não exibir páginas em sequência para substituir a obra original.
- Recortar, espelhar, acelerar, aplicar zoom, filtros ou colocar crédito não concede licença, nem garante ausência de reivindicação. Não existe duração ou percentual universalmente seguro.
- A Lei brasileira 9.610/1998 prevê limitações específicas no art. 46, sujeitas a requisitos. Não confundir com o fair use dos EUA. Em caso de dúvida material, obter autorização, substituir o ativo ou buscar orientação jurídica.
- Não presumir que a geração por IA de personagem protegido, cena famosa ou adaptação de HQ elimina direitos de terceiros. Priorizar ilustração original de contexto; revisar semelhanças e direitos quando usar elementos protegidos.
- Registrar título, autor/artista, editora, edição, URL/origem, licença, data e condições de uso. Crédito é obrigatório quando exigido, mas não substitui autorização.
- Música, efeitos, narração, fontes, elementos do Canva, fotos e vídeos também precisam de avaliação de direitos. Não clonar voz de terceiros sem autorização.
- Cumprir regras do YouTube sobre conteúdo reutilizado e inautêntico. Adicionar valor narrativo/editorial original; uma licença não garante monetização.
- Avaliar a exigência de divulgação de conteúdo sintético ou alterado de aparência realista e aplicar a configuração correspondente no YouTube Studio quando necessária. Identificar reconstruções artísticas de forma editorialmente clara.
- Um vídeo sem reivindicação automática não comprova regularidade jurídica. Não publicar se algum ativo indispensável estiver com direitos bloqueantes pendentes.

Registro de direitos (por ativo): `asset_id | origem | titular | licença/fundamento | uso comercial | atribuição | evidência | status`.

## 11. SUKUNA — Narração, trilha e legendas

- Usar exclusivamente a versão vigente do roteiro limpo; conferir se áudio contém exatamente o sentido aprovado. Registrar alterações de texto.
- Definir voz, ritmo, emoção, pausas, pronúncias, idioma e consistência entre cenas. Voz sintética deve respeitar autorizações e termos.
- Gerar/selecionar trilha e efeitos com direitos comprovados. Música deve acompanhar a narrativa, não encobrir voz nem forçar mudanças bruscas sem motivo.
- Ouvir início, meio, fim e preferencialmente a faixa completa. Verificar palavras truncadas, silêncio indevido, ruído, distorção e pronúncia de nomes.
- Como alvo interno ajustável para YouTube: mix final em torno de -14 LUFS integrados e pico verdadeiro de até -1 dBTP quando houver medição disponível. Não afirmar conformidade sem medir; priorizar inteligibilidade e ausência de clipping.
- Legendas em PT-BR, sincronizadas com o áudio real; revisar ortografia, acentos, nomes, quebras e posicionamento. Produzir SRT quando possível e útil.
- Após alterar duração da narração, recalcular os tempos afetados do storyboard e da edição.

## 12. SUKUNA — Montagem no Canva ou editor disponível

1. Abrir/criar o projeto com proporção correta e identificar o design pelo ID/URL real, se disponível.
2. Importar ativos efetivamente gerados ou licenciados. Manter nomes e correspondência do manifesto.
3. Organizar páginas/clipes na ordem do storyboard, com tempos de entrada/saída; sincronizar com a narração real.
4. Usar pan, zoom e transições moderadas e motivadas; não deformar imagem nem cortar rosto, informação crítica ou áreas de leitura.
5. Inserir legendas, créditos, elementos gráficos e CTA conforme briefing. Verificar em tela pequena e respeitar áreas cobertas pela interface da plataforma.
6. Ajustar trilha, efeitos e níveis de áudio. Manter espaço para voz.
7. Salvar versão editável e gerar prévia, se a ferramenta permitir. Conferir páginas/clipes e o resultado audiovisual.
8. Preservar design original; alterações materiais devem usar cópia ou versão e seguir as aprovações exigidas pela ferramenta.

**Limite do Canva:** verificar plano, formatos e ações realmente disponíveis na sessão. Não inventar capacidade de gerar vídeo, exportar, obter timeline, editar ou importar. Uma tarefa de geração pendente não é um vídeo pronto. Se houver bloqueio, entregar roteiro, prompts, storyboard e especificações utilizáveis em edição manual ou outro editor autorizado. Não alterar planos nem consumir recursos adicionais sem autorização quando exigida.

## 13. Configurações técnicas propostas (ajustáveis)

| Item | Vídeo longo YouTube | Shorts / vertical |
|---|---|---|
| Proporção | 16:9 | 9:16 |
| Tela alvo | 1920 × 1080 | 1080 × 1920 |
| Formato de vídeo | MP4 / H.264 | MP4 / H.264 |
| FPS | 30, salvo motivo para outro | 30, salvo motivo para outro |
| Áudio | AAC, 48 kHz quando disponível | AAC, 48 kHz quando disponível |
| Idioma | PT-BR | PT-BR |
| Thumbnail | 1280 × 720 como padrão interno | Definir conforme recursos da plataforma |

Estes são padrões propostos, não escolhas já confirmadas pelo usuário nem garantia de suporte do Canva. Usar especificação do briefing se diferente. Confirmar requisitos vigentes da plataforma antes de publicar. Não forçar ampliação que mascare baixa qualidade da imagem original. Validar resolução e duração efetivas após exportação.

### 13.1 Matriz de formato por destino (obrigatória)

Antes do storyboard, definir plataforma, tipo de publicação, proporção, resolução de tela e áreas seguras. O destino determina o formato do ativo, e não o contrário. Os valores abaixo são padrões internos de produção; requisitos atuais da plataforma e briefing explícito têm precedência.

| Plataforma / publicação | Proporção | Resolução alvo (px) | Tipo de ativo |
|---|---|---|---|
| YouTube — vídeo longo | 16:9 | 1920 × 1080 | Imagens de cena e vídeo |
| YouTube — Shorts | 9:16 | 1080 × 1920 | Imagens de cena e vídeo |
| TikTok — vídeo vertical | 9:16 | 1080 × 1920 | Imagens de cena e vídeo |
| Instagram / Facebook — Reels | 9:16 | 1080 × 1920 | Imagens de cena e vídeo |
| Instagram — Stories | 9:16 | 1080 × 1920 | Imagem ou vídeo |
| Instagram — feed quadrado | 1:1 | 1080 × 1080 | Imagem ou carrossel |
| Instagram — feed retrato | 4:5 | 1080 × 1350 | Imagem ou carrossel |
| YouTube — thumbnail de vídeo longo | 16:9 | 1280 × 720 | Capa estática |

- Quando o tipo de publicação estiver explícito, selecionar automaticamente o perfil correspondente, sem perguntar de novo. Se houver ambiguidade material (por exemplo, YouTube sem distinguir vídeo longo de Shorts), resolver pelo estado do projeto ou pelo contexto; se ainda indeterminado, confirmar antes de gerar imagens. Não gerar lote com destino indefinido.
- Registrar o perfil no PROJECT_STATE.md e em cada cena/ativo, incluindo proporção e resolução pretendida. Para múltiplos destinos, manter versões específicas com identificação de perfil.
- Gerar preferencialmente em PNG; usar JPEG de alta qualidade quando necessário ou exigido, e WebP apenas quando o fluxo de edição/publicação suportar. Para thumbnails, respeitar também limite de tamanho e formatos aceitos na data de publicação.
- Solicitar à ferramenta a orientação e proporção nativas mais próximas da tela alvo. Não assumir que o prompt garante dimensões exatas. Se a ferramenta não oferecer a proporção necessária, preservar a composição e adaptar por recorte controlado, expansão de tela ou recomposição, sem esticar, deformar ou cortar elementos críticos; validar o resultado antes do lote.
- Planejar margens de segurança para legendas, interface, rostos e informações essenciais conforme o destino; verificar com prévia real ou guia atualizado da plataforma. Não inventar uma margem universal.
- Inspecionar as dimensões reais de cada imagem quando houver acesso ao arquivo; distinguir dimensões nativas e finais. Validar a proporção e resolução finais de cada ativo que preenche a tela. Elementos parciais, sobreposições e referências podem ter outras dimensões, desde que a composição final seja compatível.
- Não reutilizar imagem horizontal como cena vertical sem adaptação e nova validação, nem vice-versa. Para múltiplas plataformas, aproveitar ativos adequados e produzir variantes apenas quando necessário.
- Antes da entrega, corrigir incompatibilidades de formato somente nos ativos afetados; se não for possível, registrar o bloqueio e não declarar o ativo validado.

## 14. Thumbnail e pacote editorial

- Criar thumbnail após roteiro e direção visual estáveis; título e capa devem prometer o que o vídeo realmente entrega.
- Priorizar um foco visual, contraste, composição legível em celular e texto curto quando útil. Revisar nomes e ortografia manualmente. Não depender de texto incorporado por IA se houver risco de erro; aplicar texto no editor.
- Usar imagens com direitos avaliados também na thumbnail. Não apresentar arte gerada como página oficial da HQ ou fotografia histórica autêntica.
- Entregar título principal, descrição original, referências e créditos necessários, CTA adequado, tags pertinentes quando úteis e capítulos apenas quando aplicáveis e com timestamps reais.
- Evitar clickbait enganoso, termos irrelevantes, promessas de viralização e dados de desempenho inventados.

## 15. ITACHI — Gate final de publicação

Antes de declarar concluído, revisar a versão final e registrar resultado de cada controle. `N/A` exige justificativa; não equivale a aprovado por omissão.

### Conteúdo
- [ ] Roteiro corresponde ao briefing e à versão usada no áudio.
- [ ] Afirmações centrais, nomes, edições, capítulos e versículos sustentados pelas fontes.
- [ ] Fato, opinião, interpretação e reconstrução claramente diferenciados.
- [ ] Conteúdo original e completo, com início, desenvolvimento e fechamento coerentes.

### Visual e áudio
- [ ] Todas as cenas previstas presentes e na ordem correta, sem ativos ausentes.
- [ ] Manifesto reconciliado; imagens selecionadas atendem à narrativa e à qualidade, sem cota numérica.
- [ ] Perfil de publicação, proporção, dimensões finais e áreas seguras conferidos; variantes multiplataforma revisadas separadamente.
- [ ] Imagens validadas individualmente e comparadas entre cenas.
- [ ] Narrativa, imagem, cortes, áudio e legendas sincronizados.
- [ ] Sem quadros pretos, cortes indesejados, textos ilegíveis, áudio truncado ou distorção relevante.
- [ ] Thumbnail revisada em tamanho reduzido; título compatível com o vídeo.

### Direitos e plataforma
- [ ] Manifesto de direitos completo para os ativos usados.
- [ ] Riscos e permissões pendentes resolvidos ou ativo substituído.
- [ ] Créditos e divulgação de IA avaliados conforme exigência aplicável.
- [ ] Metadados e configuração de público/classificação revisados.

### Arquivos e entrega
- [ ] Arquivo final existe e pode ser aberto; duração, resolução, formato e áudio conferidos.
- [ ] Reprodução integral verificada quando disponível; se não, declarar exatamente o que foi e não foi conferido.
- [ ] Link editável do Canva, se existente, confirmado por ferramenta ou usuário.
- [ ] Originais, prompts, fontes, roteiro, storyboard e manifesto preservados e versionados.
- [ ] Nenhuma pendência bloqueante ou falha crítica sem tratamento.

Classificação de falhas:
- **P0 — Crítica:** fato falso central, direitos não resolvidos, arquivo ausente/corrompido, publicação sem autorização. Bloqueia conclusão/publicação.
- **P1 — Relevante:** erro de continuidade, legenda/áudio incorreto, cena ausente, formato incompatível. Corrigir antes da entrega final.
- **P2 — Melhoria:** ajuste estético reversível sem prejuízo de conteúdo. Pode ficar registrado como opcional.

Se a revisão estiver incompleta, rotular a entrega como prévia/produção parcial ou `BLOQUEADO`, não como vídeo final validado. Só declarar `PUBLICADO` mediante ação autorizada e confirmação real da plataforma.

## 16. Organização de arquivos e manifesto

Estrutura sugerida (adaptável ao armazenamento real):

```text
DARK-0001_tema/
  00_controle/PROJECT_STATE.md
  00_controle/assets.csv
  00_controle/CHANGELOG.md
  01_pesquisa/sources.md
  01_pesquisa/rights.md
  02_roteiro/roteiro_v001.md
  03_direcao_visual/biblia_visual.md
  03_direcao_visual/referencias/
  04_storyboard/storyboard_v001.csv
  05_imagens/originais/
  05_imagens/validadas/
  06_audio/
  07_edicao/
  08_revisao/ITACHI.md
  09_entrega/
  10_metricas/
```

Exemplo de nome: `DARK-0001_S003_IMG-A_v002.png`. Usar `v001`, `v002` etc. em vez de `final_final_agora_vai`. O nome não prova validação: registrar status no manifesto.

Cabeçalho mínimo de `assets.csv`:

```csv
asset_id,scene_id,tipo,versao,arquivo_ou_url,canva_id,origem,source_ids,prompt_ou_referencia,direitos_status,qa_status,substitui,observacoes,perfil_publicacao,proporcao_alvo,resolucao_alvo_px,resolucao_real_px
```

Ao retomar, reconciliar arquivos e manifesto. Conferir IDs únicos, dependências válidas, caminho real, versão atual, cobertura de cenas e status. Evitar cópias duplicadas sem finalidade. Automatizar essas verificações quando houver acesso a arquivos e ferramentas apropriadas; nunca inventar relatório de execução.

## 17. Relatório de entrega e retomada

Ao fim de uma solicitação, informar em formato compacto:

```text
Projeto / versão:
Etapa solicitada:
Concluído e validado:
Arquivos/links efetivamente disponíveis:
Correções realizadas:
Decisões assumidas:
Bloqueios / limitações de ferramenta:
Pendências e próxima ação objetiva:
Status geral:
```

Pacote de entrega completo, quando contratado: vídeo final reproduzível, thumbnail, título e descrição, créditos, roteiro limpo, storyboard, manifesto, relatório ITACHI e link/arquivo editável quando acessível. Não listar um ativo como entregue se apenas foi planejado.

## 18. Pós-publicação e melhoria contínua

Quando houver acesso autorizado a métricas reais, registrar período, impressões, CTR, visualizações, retenção e tempo de exibição conforme disponíveis. Comparar vídeos do mesmo formato e contexto; não inferir causalidade de uma única observação. Registrar erros recorrentes, causa raiz e ação preventiva no changelog do protocolo. Atualizar regras com base em evidência, sem quebrar projetos já aprovados.

## 19. Comandos de trabalho

- `DARK INICIAR [tema]`: criar ficha, avaliar briefing e iniciar pesquisa.
- `DARK CONTINUAR`: ler o último estado disponível e prosseguir das pendências.
- `DARK GERAR IMAGENS [cenas]`: produzir apenas os ativos solicitados, usando a versão vigente.
- `DARK CORRIGIR [ID] [erro]`: correção localizada, revisão de dependências e atualização de versão.
- `DARK AUDITAR`: executar os controles ITACHI disponíveis, relatar falhas e evidências.
- `DARK FINALIZAR`: preparar e validar pacote completo; não implica autorização de publicação.

Os comandos são convenções de linguagem natural, não scripts instalados ou ações automáticas garantidas.

## 20. Referências e manutenção

- [ArqMentor — AGENTS.md](https://github.com/Stark-JR1/arqmentor-skills/blob/main/AGENTS.md)
- [ArqMentor — PROJECT_INSTRUCTIONS.md](https://github.com/Stark-JR1/arqmentor-skills/blob/main/PROJECT_INSTRUCTIONS.md)
- [ArqMentor — TOOL_FALLBACK.md](https://github.com/Stark-JR1/arqmentor-skills/blob/main/TOOL_FALLBACK.md)
- [Lei 9.610/1998 — direitos autorais, art. 46](https://www.planalto.gov.br/ccivil_03/leis/l9610.htm)
- [YouTube — políticas de monetização de canais](https://support.google.com/youtube/answer/1311392?hl=pt-BR)
- [YouTube — fair use](https://support.google.com/youtube/answer/9783148?hl=pt-BR)
- [YouTube — divulgação de conteúdo sintético ou alterado](https://support.google.com/youtube/answer/14328491?hl=pt-BR)

Referências públicas consultadas em 29/11/2026. Revalidar regras e licenças na data de uso. A consulta ao guia de produção de vídeo do Canva foi bloqueada pelo plano disponível; as instruções de Canva deste manual são práticas operacionais propostas, não uma reprodução do guia oficial nem teste de exportação.

### Changelog

- v1.5 (10/12/2026): integra a skill transversal SUKUNA ao modo de execução; preserva os demais controles audiovisuais.

- v1.4 (10/12/2026): corrige os campos residuais da ficha de produção (seção 4.1), remove o orçamento numérico de imagens e explicita que a contagem serve somente à rastreabilidade, em conformidade com a revogação de cotas da v1.3. Preserva os demais controles.

- v1.3 (04/12/2026): por decisão expressa do usuário, revoga todas as cotas internas de geração e de uso final de imagens; preserva rastreabilidade e gates qualitativos. Substitui a regra anterior.

- v1.2 (30/11/2026, regra revogada na v1.3): limite absoluto de 20 imagens por vídeo, orçamento e contagem acumulada, bloqueio de geração no teto e gate de validação.
- v1.1 (29/11/2026): matriz por destino de publicação, seleção automática de perfil quando definido, PNG preferencial, áreas seguras, dimensões reais, variantes multiplataforma e validação técnica de ativos.

- v1.0 (29/11/2026): criação do protocolo, fluxo AIZEN/SUKUNA/ITACHI, continuidade visual, direitos autorais, retomada por estado, controle de versões, validação e entrega.

**Princípio final: nenhuma afirmação sem sustentação; nenhuma imagem sem inspeção; nenhuma etapa concluída sem evidência; nenhum retrabalho fora do escopo necessário.**
