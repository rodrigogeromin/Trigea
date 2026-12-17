# 001 — Concepção do TrigeA

Data: 2026-12-17. Registro consolidado da interação inicial, não transcrição literal.

## Reflexão de origem
Uma discussão com Gemini propôs transportar os princípios de Spec-Driven Development do GitHub Spec Kit e do BMAD Method para arquitetura e interiores. BIM e BEP oferecem referências de gestão de informação; workflows visuais condicionados oferecem mecanismos para reduzir desvios. Foram propostas personas de briefing, normas, especificação, orçamento e cronograma, uma constituição de projeto e integração com ComfyUI e ferramentas de modelagem. A inexistência de um framework equivalente e os detalhes dos módulos BMAD são hipóteses a investigar, não conclusões verificadas.

## Evolução da ideia
Construir metodologia própria, independente de modelos de IA, com seis pilares: constituição, especificação, agentes, workflows, validação e artefatos. Markdown registra contexto e decisões; YAML/JSON registra contratos verificáveis. Renders são representações, não fonte de verdade geométrica.

Problemas motivadores: alterações involuntárias de portas, materiais, cores e mobiliário durante revisões visuais; perda de decisões anteriores; inconsistência entre representações. Uma mudança deve ter escopo explícito, preservar elementos protegidos e identificar artefatos impactados.

Agentes propostos: gerente de projeto, analista de briefing, designer de interiores, projetista técnico, especialista em mobiliário, iluminação, visualização, orçamento e revisor. Cada agente terá entradas, saídas, responsabilidades e critérios de conclusão. Revisores independentes avaliam evidências técnicas, estéticas, financeiras e de conformidade; decisão final humana.

## Arquitetura e execução
Git, Markdown, YAML/JSON e Python como ponto de partida; adaptadores para Codex, Claude e Gemini como possibilidades. Blender, FreeCAD, IFC/IfcOpenShell, Bonsai, SketchUp e ComfyUI são candidatos a integrações, não dependências aprovadas. Geometria determinística deve permanecer referência; geração visual condicionada não garante fidelidade absoluta.

Comandos conceituais: init, constitution, briefing, survey, concept, specify, clarify, visualize, validate, change, budget, execute. Fluxo iterativo: briefing e levantamento → conceito → especificação → visualização → validação/aprovação → executivo, com retorno para revisão.

## MVP
Projeto piloto de dormitório anonimizado: inicializar briefing e referências; consolidar geometria, materiais e restrições; produzir propostas; alterar um elemento sem regressões; relatar conformidade e rastrear decisões. Sem GUI, banco de dados ou motor próprio inicialmente.

## Decisões e questões abertas
Nome oficial: TrigeA. Repositório independente. Documentação inicial em português. Preferência conceitual por framework próprio inspirado em BMAD e Spec Kit; investigar alternativas, licenças e integrações antes de consolidar. Segurança construtiva e conformidade normativa exigem fontes confiáveis e profissionais habilitados.

## Referências para investigação
- https://github.com/github/spec-kit
- https://github.com/bmad-code-org/bmad-method
- https://docs.bmad-method.org/
