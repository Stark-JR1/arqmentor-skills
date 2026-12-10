from pathlib import Path
import sys

root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]
required=[
 'PROJECT_INSTRUCTIONS.md','AGENTS.md','AIZEN_MAP.md','TOOL_FALLBACK.md','SKILL_REGISTRY.md','DECISIONS_TO_CONFIRM.md','tests/ACCEPTANCE_TESTS.md'
]
errors=[]
for rel in required:
    if not (root/rel).exists(): errors.append(f'FALTANDO: {rel}')
skills=root/'.agents/skills'
if not skills.exists(): errors.append('FALTANDO: .agents/skills')
else:
    for d in skills.iterdir():
        if d.is_dir() and not (d/'SKILL.md').exists(): errors.append(f'FALTANDO SKILL.md em {d.name}')
core='sukuna-execution'
skill=skills/core/'SKILL.md'
if not skill.is_file():
    errors.append(f'FALTANDO: {skill.relative_to(root)}')
else:
    content=skill.read_text(encoding='utf-8-sig')
    if not content.startswith('---\nname: sukuna-execution\ndescription:'):
        errors.append('SUKUNA: frontmatter inválido')
    for marker in ('## Contrato de entrada','## Procedimento','## Limites','## Contrato de saída','itachi-release-gate'):
        if marker not in content: errors.append(f'SUKUNA: faltando {marker}')
for rel in ('AGENTS.md','PROJECT_INSTRUCTIONS.md','AIZEN_MAP.md','SKILL_REGISTRY.md','MANIFEST.md','README.md','DARK_PROTOCOLO_PRODUCAO.md','.agents/skills/aizen-router/SKILL.md'):
    path=root/rel
    if not path.is_file() or core not in path.read_text(encoding='utf-8-sig'):
        errors.append(f'SUKUNA não integrado: {rel}')
print('\n'.join(errors) if errors else 'OK - estrutura mínima e integração SUKUNA válidas')
raise SystemExit(1 if errors else 0)
