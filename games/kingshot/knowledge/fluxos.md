# Modelo de jogo e atlas lógico
Pesquisa consolidada em 02/12/2026. As fontes públicas descrevem os sistemas, mas não substituem o cliente: idioma, reino, versão, desbloqueios, bônus e ofertas tornam o layout dinâmico. Não há coordenadas utilizáveis universalmente.

## Inventário de interfaces
| Estado | Elementos a identificar | Dados necessários | Sucessor lógico |
|---|---|---|---|
| Inicial/login | Conta, carregamento, atualização | sessão e versão, sem credenciais | cidade/erro |
| Cidade | barra de recursos, filas, construção, missão, mapa | recursos, filas, progresso | prédio/crescimento/mundo |
| Prédio | nome, nível, detalhes, melhoria | nível, requisito, estoque, custo, fila | revisão da melhoria |
| Revisão de melhoria | preço, duração, botão, acelerador | custo integral, requisitos, recurso premium | fila/STOP |
| Fila | slot, relógio, tarefa | término confirmado, estado livre/ocupado | prédio/resultado |
| Academia | categorias, tecnologias e níveis | pré-requisitos, custo, pesquisa ativa | revisão/pesquisa |
| Quartéis | infantaria, arqueiros e cavalaria | tiers desbloqueados, quantidade, capacidade, fila | revisão de treinamento |
| Resultado de treino | tropas concluídas | tipo, tier, número confirmado | fila |
| Enfermaria | feridos, tratamento | capacidade, custo, fila | revisão |
| Crescimento | missões principais/secundárias | objetivo, progresso, prêmio | detalhe |
| Missões diárias | progresso, baús, reset visível | condição, recompensa e prazo | detalhe |
| Inteligência | objetivos, mapa, tempo | tipo, custo, nível e prazo | revisão |
| Aliança | ajuda, membros, contribuições, tecnologia, presentes | pedido, custo, origem | detalhe |
| Rally | lista, alvo, participante e tempo | PvE/PvP, capacidade, duração, disponibilidade | revisão; nunca auto PvP |
| Mapa mundial | recursos, tropas, busca e alvos | alvo, nível, localização aproximada, tempo de marcha | busca/detalhe |
| Busca | tipo de alvo, nível, filtros | resultado, distância/tempo, disponibilidade | detalhe |
| Alvo PvE | espécie, nível, poder, recompensa | custo vigor, risco, ETA | revisão |
| Formação | heróis, classes, tamanho da marcha | capacidade, tropas disponíveis | revisão |
| Marchas | ida/retorno/coleta, timer | capacidade livre e destino | mundo |
| Inventário | itens, quantidade, categorias | estoque e unidade | detalhes |
| Heróis | lista, fichas, estrelas, habilidades, equipamento | atributos e custo | detalhes |
| Arena/Conquista | formação, tentativas, adversário | modo, custo, recompensa | revisão |
| Eventos/calendário | prazo, requisitos, pontos | duração, objetivos, regras particulares | detalhe |
| Comércio/VIP | ofertas, gemas, preço, cartões, moedas | identificador de risco; não entrar | STOP |
| Login/checkout externo | confirmação, credenciais, pagamento | nenhum a coletar | STOP |
| Erro/rede/popup | mensagem, overlay, foco fora do jogo | motivo, validade da observação | STOP |

Mapa é funcional, não comprovação de rotas visuais. Use knowledge/atlas_publico.json para referência externa, não como template de toque. Tela não reconhecida não é uma tela segura. Não publicar capturas pessoais.

## Contratos de missão (motor em simulação)
| Missão | Gatilho | Critério | Saída proposta | Confirmação futura |
|---|---|---|---|---|
| Construção | slot livre confirmado | primeira meta abaixo do alvo; dependências e custo conhecidos | nível seguinte | fila mudou e prédio correto |
| Treino | fila da classe livre | tier mais alto desbloqueado, custo comum dentro da reserva, lote permitido | classe, tier, lote | fila ocupada e tier correto |
| Pesquisa | academia livre | categoria prioritária, tecnologia elegível | tecnologia/custo | fila ativa |
| Ajuda | pedido disponível | pedido válido, nenhuma cobrança | ajuda | pedido removido |
| Rally | marcha livre e pedido de aliança | alvo PvE, custo e risco conhecidos | revisar participação | marcha/inscrição confirmada |
| Caça | nenhuma prioridade superior elegível | nível em ordem, menor ETA <= limite, vigor após reserva, PvE e capacidade | candidato | marcha a destino correto |
| Coleta | etapa futura | campo, produção, tempo e tropas | recomendar | estado de coleta |
| Recompensas | etapa futura | origem confirmada como gratuita sem checkout | recomendar | recompensa confirmada |

Cada ciclo retorna uma única proposta, não uma sequência de cliques. Não usar um timer estimado como prova de conclusão. Não inferir que fila vazia após desconexão é fila livre. Planejamento de combate é apenas simulação. O jogo tem caça automática nativa; segundo FAQ oficial, prioriza níveis mais altos dentro da área definida. Isso difere da ordem ascendente solicitada; não comprar acesso ou automatizar pelo cliente externo.

## Segurança independente
- Compra zero: dinheiro, saldo, gemas, VIP, assinatura, moedas de loja, troca, compra de recurso, finalização instantânea e aceleração são proibidos. Custo desconhecido é bloqueado. Custos ordinários (alimento, madeira, pedra, ferro e vigor) só existem no simulador com reservas.
- Nenhum código nesta branch contém toque/gesto/execução de jogo. O OCR e o simulador não compartilham um executor. Não existe flag para habilitar executor real.
- OCR pode falhar, popups mudam e validação textual não garante bloqueio. Para garantia técnica, o agente não recebe acesso direto a interface sensível e não controla os meios de pagamento. Configure autenticação de compra no Android; ela não cobre necessariamente pagamento externo/saldo.
- Termos Century Games restringem ferramentas auto/macro que violem licença. Antes de qualquer executor ao vivo, obter confirmação da editora para o escopo. Não usar contorno de anticheat, proxies, emuladores para mascarar, memória de jogo, APK modificado ou credenciais.
- Estudos e teste apenas em estados sintéticos. Estado real: observação e recomendações manuais. Qualquer alteração requer novo gate da editora, segurança e calibração.

## Evidência e cobertura
| Módulo | Pesquisa | Implementação | Validação |
|---|---|---|---|
| Edifícios e economia | catálogo + fontes | prioridades e orçamento sintético | testes |
| Exército | classes e filas | tier e lote sintéticos | testes |
| Academia | categorias | regra sintética | smoke test |
| Aliança/rally | sistemas e eventos | proposta sintética | smoke test |
| Mapa/PvE | busca, ETA e vigor | seleção sintética | testes |
| Heróis, inventário, eventos | catálogo e atlas | observação OCR | referências públicas |
| Interface completa | estados lógicos | léxico OCR | 9 referências públicas; cliente real não calibrado |
| Compra Zero | regras e custos | não existe executor real | testes |
| Controle real | não autorizado pela editora | não implantado | pendente |
