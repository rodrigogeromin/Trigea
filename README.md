# TrigeA — Multidisciplinary Architecture, Engineering & Design Framework

Framework colaborativo de personas e skills de IA para arquitetura e design de interiores, capaz de materializar conceitos em artefatos técnicos por meio de aplicações externas.

Inspirado principalmente no BMAD, com composição declarativa em TOML, instruções Markdown, contexto persistente e governança humana. Não adota Constitution como abstração.

## Documentação
- [Concepção original (histórico)](docs/brainstorm/001-project-inception.md)
- [Evolução para personas e skills](docs/brainstorm/002-persona-and-skill-driven-architecture.md)
- [Proposta de execução e integração](docs/proposals/001-execution-and-integration-layer.md)
- [Visão](docs/vision.md)
- [Arquitetura](docs/architecture.md)
- [Princípios](docs/principles.md)
- [Roadmap](docs/roadmap.md)

## v0.0.1 — experimental

Primeiro recorte: Chippendale, skill de mobiliário, workflow TOML e importador Ruby para SketchUp Desktop. Não há runtime de agentes próprio; AGENTS.md orienta agentes externos.

```bash
git clone https://github.com/rodrigogeromin/Trigea.git
cd Trigea
python3 trigea.py validate examples/desk.json
python3 -m unittest discover -s tests
```

Abra o repositório no Codex e solicite atuação como Chippendale, ou use o JSON de exemplo diretamente. Siga o [guia de integração SketchUp](docs/sketchup.md) para carregar o importador e criar geometria editável.

Status: código experimental em main; teste real no SketchUp, tag/release e licença pendentes. Não é projeto executivo certificado.


## Pesquisa e validação técnica

[Research Engine e Specification Validator](docs/proposals/002-evidence-driven-research-and-validation.md): proposta v0.0.1 para pesquisa contextual em fontes oficiais, validação e referências obrigatórias. Implementação pendente.

## Research Engine experimental
[Instalação e uso](docs/research.md). MCP, busca Brave opcional, leitura pública restrita, registro de fontes, validação numérica e relatórios. Testes reais pendentes.


## Evolução multidisciplinar

TrigeA — Multidisciplinary Architecture, Engineering & Design Framework. Arquitetura de edificações e interiores são domínios pares. O MVP v0.0.1 inclui piloto residencial conceitual e mobiliário, compartilhando pesquisa, evidências, validação e SketchUp. Consulte docs/proposals/003-multidisciplinary-architecture.md e docs/residential-building.md. Coordination Engine, IFC e ferramentas especializadas permanecem propostas; não há certificação ou projeto executivo automatizado.
