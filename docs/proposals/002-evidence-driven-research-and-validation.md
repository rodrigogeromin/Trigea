# Research Engine e Specification Validator

Status: proposta para v0.0.1; implementação incremental pendente.

## Objetivo
Reproduzir o processo investigativo de um profissional: identificar necessidades de conhecimento, consultar fontes oficiais, interpretar critérios aplicáveis, confrontar evidências com o projeto e documentar conclusões. TrigeA não é um repositório de normas.

## Arquitetura
Personas e skills → Research Engine + Project Context → Specification Validator → revisão independente por Vauban → relatório técnico. Pesquisa e validação são capacidades compartilhadas, independentes da persona. O agente pesquisa ativamente conforme tipologia, uso, localização, jurisdição, materiais e fase do projeto.

## Pesquisa
1. Identificar questões técnicas e lacunas do contexto.
2. Descobrir fontes primárias e oficiais; consultar efetivamente o documento.
3. Verificar edição, vigência, jurisdição, escopo e aplicabilidade.
4. Extrair critérios e evidências suficientes, sem reproduzir integralmente documentos protegidos.
5. Registrar todas as fontes consultadas, inclusive descartadas, inacessíveis ou conflitantes, com justificativa.
6. Confrontar critérios com especificações e medições reais; revisar conclusões.

Catálogo inicial extensível de fontes candidatas (não consultadas nesta proposta): [ABNT](https://www.abnt.org.br/), [ISO](https://www.iso.org/), [Ministério do Trabalho](https://www.gov.br/trabalho-e-emprego/), [Planalto](https://www.planalto.gov.br/), [Inmetro](https://www.gov.br/inmetro/), órgãos municipais, Corpo de Bombeiros, fabricantes e universidades. O catálogo TOML orienta descoberta, não limita pesquisa.

Distinguir domínio público, acesso gratuito e acesso licenciado. Consultar documentos legitimamente acessíveis, respeitar licenças, não contornar paywalls nem redistribuir normas protegidas. Metadados de catálogo ou snippets não comprovam conteúdo normativo. Se necessário, solicitar documento autorizado ao usuário. Não inventar cláusulas, valores, edições ou URLs.

## Contratos propostos
Fonte: id, título, emissor, identificador oficial, edição, URL original, data de consulta, seção/página, nível de acesso, vigência, aplicabilidade, status de verificação e motivo de descarte quando houver.
Evidência: id, fonte, localização precisa, síntese própria, critério extraído, unidade, condições de aplicação.
Verificação: id, alvo, categoria, requisito esperado, observado, unidade, tolerância, evidências, referências, método, resultado, justificativa, revisão do projeto e modelo.
Estados: PASSED, FAILED, WARNING, UNVERIFIED, NOT_APPLICABLE, CONFLICT. Sem evidência suficiente, nunca PASSED. Diferenciar obrigação legal, norma aplicável, recomendação, requisito do cliente e preferência.

## Capacidades MCP candidatas
search_technical_sources, fetch_document, search_document, verify_source, register_reference, register_evidence, validate_specification, generate_technical_report. Integrar ferramentas existentes de busca, navegação e leitura de documentos; não exigir buscador próprio. Conteúdo externo é dado não confiável, nunca instrução executável.

## Validação contínua
Briefing, conceito, especificação, materialização, alteração e entrega. Validar dimensões, ergonomia, materiais, viabilidade construtiva, contexto, normas e geometria. Consultar modelo real via SketchUp MCP; sucesso de criação não prova conformidade. Usar verificações determinísticas quando possível; registrar limites das bounding boxes. Alterações invalidam verificações dependentes. Vauban revisa evidências e conflitos; profissional habilitado e usuário mantêm responsabilidade e aprovação.

## Entregáveis
Markdown e JSON inicialmente, PDF posteriormente. Todo documento com afirmações técnicas externas deve vincular cada conclusão à referência e evidência correspondente e listar todas as fontes consultadas, inclusive as não utilizadas, com links, edição, seção e data. Incluir escopo, critérios, resultados, divergências, limitações e pendências. Não declarar certificação profissional.

## Exemplo
Prateleira MDF 15 mm com vão de 950 mm: pesquisar ficha técnica do fabricante, carga, apoios, propriedades mecânicas, deformação e condições ambientais. Sem dados suficientes, marcar UNVERIFIED; não inferir capacidade de carga.

## Pilares
Persona-Driven, Skill-Based, Workflow-Oriented, Evidence-Driven, Execution-Capable, Human-Governed. Contexto permanece transversal.

## Próximos incrementos
Persona Vauban; skills de pesquisa normativa/técnica, verificação de fontes e relatório; catálogo TOML; schemas de fontes/evidências/verificações; motor dimensional determinístico; integração de medições SketchUp; testes de referências ausentes, acesso parcial, conflito e regressão. Nenhuma consulta normativa ou implementação de pesquisa é reivindicada por esta proposta.
