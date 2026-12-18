# SketchUp — integração experimental
Requer SketchUp Desktop com Ruby API (Windows/macOS); não funciona no SketchUp Web. Python 3.11+ para validação externa. Não há execução headless nem servidor MCP nesta versão.

1. Clone o repositório.
2. Execute `python3 trigea.py validate examples/desk.json`.
3. Abra um modelo vazio no SketchUp Desktop e a Ruby Console.
4. Execute `load 'C:/caminho/Trigea/adapters/sketchup/trigea.rb'` (ajuste o caminho absoluto; no macOS use /Users/...).
5. Extensions > TrigeA: importar JSON. Selecione examples/desk.json.
6. Confira as três peças agrupadas e editáveis; salve o relatório JSON quando solicitado e salve o SKP manualmente.

Cada importação cria um novo grupo; não substitui o anterior. Undo desfaz a operação. O relatório verifica dimensões das caixas, não colisões, resistência ou montagem. Se o relatório não for salvo, a geometria continua criada. Não há sincronização bidirecional ainda.

## Uso com agente
Abra o repositório no Codex ou outro agente que leia AGENTS.md. Solicite: "Atue como Chippendale e desenvolva uma bancada; confirme as dimensões e gere o JSON para SketchUp". Valide e importe como acima. Não existe chat ou orquestrador próprio ainda.

## Próximas investigações
Empacotar RBZ, componentes reutilizáveis, materiais, tags, cenas, exportação de quantitativos, leitura de entidades e atualização por ID, LayOut, compatibilidade por versão e transporte local/MCP. Ver https://ruby.sketchup.com/ e https://developer.sketchup.com/. Teste real no Desktop pendente.
