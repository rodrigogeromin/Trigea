# TrigeA MCP — SketchUp 2025 Windows

Experimental. Execute Python, Codex e SketchUp no mesmo Windows (não WSL nesta etapa). Python 3.11+, Git e Codex instalados.

PowerShell:
```powershell
git clone https://github.com/rodrigogeromin/Trigea.git
cd Trigea
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe build_rbz.py
$env:TRIGEA_TOKEN = (.\.venv\Scripts\python.exe -c "import secrets; print(secrets.token_hex(32))")
$env:TRIGEA_TOKEN
Start-Process -FilePath (Resolve-Path .\.venv\Scripts\python.exe) -ArgumentList 'bridge_server.py' -WorkingDirectory (Get-Location).Path
codex mcp add trigea -- (Resolve-Path .\.venv\Scripts\python.exe).Path (Resolve-Path mcp_server.py).Path
codex
```
No SketchUp, Extension Manager > Install Extension, selecione dist/trigea-0.0.1.rbz. Extensão não assinada: avalie a política de carregamento e confie apenas no código revisado. Extensions > TrigeA Bridge > Connect, informe o token exibido. Não compartilhe o token. Inicie Codex na mesma sessão PowerShell para herdar o token. Use /mcp para verificar as ferramentas.

Abra um modelo vazio. Peça: "Chippendale, inspecione o modelo ativo, proponha uma bancada de 1200 x 600 x 750 mm e, após minha aprovação, crie as peças usando as ferramentas MCP". A extensão solicita confirmação local para mutações. Salve o SKP manualmente. Undo nativo desfaz a última operação. Leia logs na Ruby Console.

Arquitetura: MCP stdio → fila HTTP autenticada em loopback → polling Ruby via UI.start_timer → Ruby API na thread de UI. Não expor porta 8765 à rede. Não há execução de Ruby arbitrário. Leituras limitadas a 200 entidades de nível superior; dimensões são bounding boxes globais, não espessuras locais. Resize experimental somente grupos raiz criados pelo TrigeA; não redimensionar grupos rotacionados ou editados manualmente. Não há persistência da fila; timeout pode deixar operação pendente, inspecione antes de repetir. Confirmação pode exceder timeout. Logs básicos no console, sem painel HtmlDialog ainda. O modelo não é certificado para fabricação.

Teste manual: conectar; get_model_info; listar seleção; criar três caixas; criar componente; redimensionar caixa raiz não rotacionada; conferir medidas; Undo; rejeitar mutação; desconectar. Testar em cópia, nunca em projeto de produção. CI não substitui teste real no SketchUp.
