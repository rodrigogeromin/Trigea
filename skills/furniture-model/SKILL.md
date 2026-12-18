---
name: furniture-model
description: Execute furniture-model quando solicitado pelo workflow ou quando a competência for necessária ao projeto.
---

# Modelar mobiliário
Produza JSON conforme examples/desk.json: schema_version 1, unit mm, parts com id, origin e size (três números). Confirme dimensões e posição. Execute python3 trigea.py validate caminho.json. Importe via extensão SketchUp. Leia relatório e confira geometria. Não confunda modelo preliminar com projeto executivo.

## Entradas
Contexto e revisão confirmados, requisitos, unidades e evidências disponíveis. Identifique lacunas antes de executar.

## Competências relacionadas
furniture-design, material-specification, construction-detailing. Consulte seus SKILL.md quando necessárias; delegue a persona competente se não estiverem no portfólio atual.

## Entregáveis e critérios
Registre procedimento, resultados, IDs de requisitos, fontes, revisão e pendências. Verifique consistência e rastreabilidade; sem evidência suficiente, UNVERIFIED. Não declare execução de ferramenta sem retorno real. Solicite aprovação humana para mudanças relevantes.
