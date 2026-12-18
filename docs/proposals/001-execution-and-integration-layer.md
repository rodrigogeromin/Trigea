# Proposta 001 — Camada de execução e integração

Status: proposta, não implementação.

## Objetivo
Converter intenção, decisões e conceitos em artefatos técnicos editáveis, verificáveis e utilizáveis. Integração é parte do núcleo arquitetural desde o MVP, não uma etapa opcional posterior.

## Fluxo
Interação → extração de requisitos e ambiguidades → proposta de alteração → aprovação quando necessária → modelo de dados estruturado → skill → resolução de capacidade → adaptador → aplicação externa → artefato + evidências → validação → contexto atualizado.

Não converter indiscriminadamente toda fala em geometria: distinguir hipótese, preferência, decisão e requisito; preservar origem e pedir esclarecimento para dimensões desconhecidas.

## Contratos
Persona: identidade, instruções, skills, colaboração e permissões.
Skill: entradas tipadas, saídas, capacidades necessárias, critérios de aceitação.
Workflow: dependências, etapas, aprovação e tratamento de falhas.
Tool adapter: capacidades, versões, formatos, unidades, sistema de coordenadas, operações suportadas, limites, modo de execução e erros.
Artifact: identificador, tipo, formato, localização, revisão de origem, ferramenta/versão, hash quando aplicável, estado e evidências de validação.

TOML descreve composição; Markdown instrui; JSON ou formatos de domínio transportam dados estruturados. Schemas e runtime validarão contratos.

## Exemplo conceitual TOML
```toml
[skill]
id = "furniture-model"
instructions = "SKILL.md"

[inputs]
required = ["furniture-specification"]

[execution]
capability = "geometry.parametric.create"

[outputs]
artifacts = ["editable-model", "geometry-report"]

[validation]
checks = ["dimensions", "units", "artifact-openability"]
```

```toml
[adapter]
id = "freecad-local"
capabilities = ["geometry.parametric.create"]
transport = "local-process"
formats = ["FCStd", "STEP"]
```

Os exemplos são contratos candidatos, não APIs implementadas.

## Aplicações candidatas
- FreeCAD: modelagem paramétrica, FCStd/STEP, desenhos via TechDraw.
- Blender: cenas editáveis, visualização e renderização via Python.
- IfcOpenShell/Bonsai: interoperabilidade IFC e propriedades BIM.
- SketchUp: integração via extensões/API conforme ambiente e licença.
- ComfyUI: exploração visual condicionada; não certifica geometria.
- Ferramentas de otimização de corte e planilhas: quantitativos e fabricação.

Avaliar APIs, execução headless, licenças, compatibilidade e fidelidade antes de selecionar. MCP é um transporte possível, não requisito; scripts locais, CLI e APIs também são válidos.

## Governança operacional
Resolver capacidades por contrato, não por marca. Validar entradas e saídas, usar execução isolada e permissões mínimas, limitar caminhos e operações, não executar comandos arbitrários gerados pelo modelo. Registrar logs, falhas, versões e proveniência. Repetições devem evitar efeitos duplicados; alterações destrutivas requerem autorização. Não marcar artefato como concluído sem evidência de geração e validação. Importar alterações externas como propostas, sem sobrescrever decisões aprovadas silenciosamente.

## MVP vertical
Mobiliário retangular simples: briefing → especificação dimensional → geração paramétrica real → arquivo nativo editável e STEP → lista de peças CSV → verificação dimensional e abertura do arquivo → alteração de uma dimensão com regeneração e preservação dos elementos não afetados. Usar dados sintéticos. FreeCAD/Python é candidato inicial, sujeito a teste.

Aceitação: arquivo abre na aplicação alvo; dimensões e unidades coincidem com entradas aprovadas; quantitativos derivam da mesma geometria; alteração é rastreável; falhas bloqueiam conclusão; revisão humana distingue modelo preliminar de documento liberado para fabricação. Plano de corte otimizado, BIM completo e render fotorrealista ficam fora do primeiro recorte.

## Questões abertas
Runtime próprio versus integração com runtimes existentes; seleção do primeiro adaptador; schema geométrico; formato de distribuição; licenças; estratégia de armazenamento de binários. Não há implementação nem teste executado nesta proposta.
