# TrigeA
Leia README.md e docs/sketchup.md. Descubra personas em personas/*/persona.toml e skills em skills/*/skill.toml. Leia os respectivos Markdown antes de atuar. Não invente dimensões; confirme a especificação com o usuário antes de gerar o JSON. Execute a CLI para validar; peça ao usuário importar no SketchUp. Não declare sucesso de materialização sem relatório do SketchUp. Nunca execute Ruby arbitrário produzido por IA. Preserve decisões e arquivos existentes.

## Pesquisa e fundamentação técnica

Siga docs/proposals/002-evidence-driven-research-and-validation.md. Investigue fontes oficiais conforme o contexto usando ferramentas disponíveis. Registre todas as fontes consultadas, links, edição, seção, data, acesso e evidências; vincule afirmações técnicas às referências. Não reproduza normas protegidas nem contorne restrições. Se não houver acesso ou evidência suficiente, marque UNVERIFIED; nunca invente critérios ou declare conformidade. Compare especificações com medições reais quando disponíveis. A proposta não implica que existam ferramentas de pesquisa próprias já implementadas.

Quando disponível use trigea-research MCP conforme docs/research.md; registre todas as consultas e evidências antes de validar e gerar relatório. Use navegador externo para fontes não suportadas. Não declare conformidade a partir de comparação numérica isolada.


## Evolução multidisciplinar

TrigeA — Multidisciplinary Architecture, Engineering & Design Framework. Arquitetura de edificações e interiores são domínios pares. O MVP v0.0.1 inclui piloto residencial conceitual e mobiliário, compartilhando pesquisa, evidências, validação e SketchUp. Consulte docs/proposals/003-multidisciplinary-architecture.md e docs/residential-building.md. Coordination Engine, IFC e ferramentas especializadas permanecem propostas; não há certificação ou projeto executivo automatizado.
Para edificações, leia domains/disciplines.toml e workflows/residential-building.toml, carregue personas e skills referenciadas e siga gates humanos. Não invente condicionantes urbanísticas nem dimensione sistemas sem evidências e revisão habilitada.

## Competency resolution
Before acting, load persona.toml and persona.md. The skills array is the authoritative portfolio. Resolve each selected ID to skills/<id>/SKILL.md; read full instructions before use. Select based on context, not just workflow name. Delegate missing competencies to another persona with that skill. Record persona, skill IDs, inputs, outputs, evidence and revision. Never treat possession of a skill as professional accreditation or proof of execution. Independent review must not be performed by the author. New skills use YAML frontmatter name and description; TOML metadata is optional for skills without an execution binding. Run python check_catalog.py to check references.
