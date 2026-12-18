# Research Engine experimental
Use o mesmo ambiente Python do SketchUp. Defina TRIGEA_PROJECT para uma pasta de projeto privada. Registre o MCP:
```powershell
$env:TRIGEA_PROJECT = "$PWD\project"
codex mcp add trigea-research -- (Resolve-Path .\.venv\Scripts\python.exe).Path (Resolve-Path research_mcp.py).Path
```
Solicite a Vauban pesquisar fontes oficiais com as ferramentas web disponíveis no agente, registrar cada consulta, evidências e critérios, confrontar com medições do SketchUp e gerar relatório. A pesquisa web depende de ferramenta externa; este servidor não navega nem verifica autenticidade automaticamente. Registro local JSON, um processo escritor por projeto. Não publique documentos privados. Use IDs novos a cada revisão. Relatórios validation.md e validation.json. Comparações equal/minimum/maximum; referências incompletas resultam UNVERIFIED. A vigência, aplicabilidade, conflitos e autenticidade exigem revisão humana. Não certifica normas.
## Pesquisa integrada
Configure BRAVE_SEARCH_API_KEY para search_technical_sources (Brave Search API, conta própria). fetch_document consulta HTML/PDF públicos HTTPS de hosts oficiais permitidos, sem redirects; demais fontes via navegador do agente. Extração parcial e scans exigem revisão. Registre manualmente cada consulta e evidência; não confunda acesso com verificação. Não há bypass de login.
