# Arquitetura conceitual

Proposta inicial, sujeita a revisão.

Constituição → especificações → agentes/workflows → artefatos → validação → aprovação humana.

- Constituição: regras e restrições.
- Especificações: contratos estruturados YAML/JSON e contexto Markdown.
- Agentes: responsabilidades e contratos de entrada/saída.
- Workflows: etapas iterativas e gates de aprovação.
- Validação: schemas, verificações determinísticas e revisão independente.
- Artefatos: plantas, modelos, renders, memoriais e quantitativos.

Mudanças devem declarar escopo, elementos protegidos, dependências e artefatos afetados. A revisão produz evidências e divergências; o humano decide. Git registra versões e decisões.

Integrações candidatas: Blender, FreeCAD, IFC/IfcOpenShell, ComfyUI, SketchUp e adaptadores de agentes. Nenhuma selecionada definitivamente. Não há motor próprio previsto para o MVP.
