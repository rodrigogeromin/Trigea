# Arquitetura conceitual

Proposta inicial revisada. Personas e skills são o núcleo da experiência.

Personas → skills/workflows → contexto estruturado → execução/adaptadores → aplicações externas → artefatos → validação/aprovação → contexto atualizado.

- Personas: identidade, especialidade, responsabilidades e colaboração.
- Skills: capacidades reutilizáveis com contratos de entrada/saída.
- Workflows: composição declarativa TOML, dependências e aprovações.
- Contexto: briefing, requisitos, restrições, preferências, decisões e especificações; sem Constitution.
- Execução e integração: resolução de capacidades, adaptadores, scripts, APIs e MCP opcional.
- Artefatos: modelos editáveis, plantas, renders, memoriais, quantitativos e planos de fabricação.
- Validação: schemas, verificações determinísticas e revisão independente.

TOML conecta componentes; Markdown contém instruções; formatos estruturados e de domínio transportam dados. Mudanças declaram escopo e impacto; Git registra decisões. Artefatos têm proveniência e revisão de origem. A geometria verificável prevalece sobre representação generativa em questões dimensionais.

Integrações candidatas: FreeCAD, Blender, IFC/IfcOpenShell, ComfyUI, SketchUp. Nenhuma selecionada definitivamente. Ver [proposta de execução](proposals/001-execution-and-integration-layer.md).


## Evolução multidisciplinar

TrigeA — Multidisciplinary Architecture, Engineering & Design Framework. Arquitetura de edificações e interiores são domínios pares. O MVP v0.0.1 inclui piloto residencial conceitual e mobiliário, compartilhando pesquisa, evidências, validação e SketchUp. Consulte docs/proposals/003-multidisciplinary-architecture.md e docs/residential-building.md. Coordination Engine, IFC e ferramentas especializadas permanecem propostas; não há certificação ou projeto executivo automatizado.
