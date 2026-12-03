# ArqMentor Games — Kingshot
Fonte única de verdade para planejamento local, pesquisa, OCR e simulação de missões. A branch principal do ArqMentor permanece intacta. Não se trata de cópia do jogo.
## Status
Este projeto integra a pesquisa e os protótipos anteriores, sem exigir downloads incrementais. Conhecimento público cobre os sistemas principais; o mapa exato de todos os elementos no cliente não está calibrado. A política Compra Zero é obrigatória. O simulador não interage com Android e não existe executor de toque nesta versão. Os termos da editora restringem automações externas em violação de licença. A liberação do controle real depende da autorização da editora e de validação independente no telefone.
## Executar, quando desejar
Python 3.12 recomendado, Windows, sem Codex para simulação:
    python -m unittest discover -s tests -v
    python engine.py examples/state.json --steps 10
O estado é fictício, não sua conta. Ajuste mission.json para alterar metas e prioridades. Quando simular conclusão, altere o estado sintético: nível concluído, slot livre, opções de custo verificadas. O simulador para quando não há proposta elegível. Não há temporizadores de jogo real.
OCR opcional:
    python -m pip install -r requirements.txt
    python vision.py caminho-da-captura.png --out report.json
    python memory.py report.json
Tesseract instalado separadamente com português/inglês; use --tesseract caminho se não estiver no PATH. Captura manual já existente; neste repositório nenhum serial ou dados pessoais.
## Arquitetura
knowledge (catálogos, mapa, fontes, referências) -> vision (OCR incerto) -> memory (SQLite separado por origem) -> engine (planejamento ESTRITAMENTE sintético) -> relatório. Codex interpreta instruções e mantém o projeto, não precisa analisar cada evento. Não misturar relatório OCR com estado confirmado de simulação.
## Plano de release único
- Pesquisa consolidada, catálogo, atlas lógico e fontes: entregue.
- Motor de missões, Compra Zero, simulação e memória OCR: entregue.
- Testar decisão/recusas; testar OCR com referência pública: entregue em ambiente de desenvolvimento.
- Calibração do cliente completo, captura por estado sem ação automática, validação de campos: pendente da máquina real.
- Controle real automatizado: bloqueado por conformidade, segurança e falta de validação. Não confundir uma simulação funcional com bot jogando.
- Dashboard local e entrada por voz: evoluções após consolidar estado e missões, não necessárias para decidir.
## Regras de continuidade
Uma base versionada, alterações acumuladas, nenhuma distribuição de pacote por etapa. Leia AGENTS.md. Não postar imagens do usuário, tokens, segredos, logs de conta ou banco.

## Monitor de leitura local (opcional)
Quando o conjunto estiver pronto para instalação, em Windows com o jogo aberto:
    python monitor.py --adb "X:\02_RUNTIME\platform-tools\adb.exe" --serial SEU_SERIAL --watch --interval 30
O monitor verifica o pacote em primeiro plano antes e depois da captura, ignora imagens idênticas, executa OCR local e armazena somente relatório em SQLite. Interrompe ao detectar tela desconhecida, alerta comercial, mudança de foco ou erro. Nenhum toque. Não armazena a imagem bruta; exclui texto e números do relatório de alerta comercial. A checagem de foco não elimina totalmente risco de overlays; use em dispositivo dedicado e não abra apps privados durante a monitoração. Não execute dentro de Codex com permissões de ADB irrestrito. Se o Android apresentar formato de dumpsys diferente, o monitor falha fechado. Teste real ainda pendente. Ctrl+C encerra.
