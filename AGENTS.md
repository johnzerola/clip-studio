# Instalação assistida do Clip Studio

1. Trabalhe na pasta extraída que contém `Instalar.cmd`. Leia [README.md](README.md) e [docs/INSTALACAO.md](docs/INSTALACAO.md).
2. Execute `Instalar.cmd --verificar`. Se faltar o ambiente local, use `powershell.exe -NoProfile -ExecutionPolicy RemoteSigned -File .\scripts\install.ps1`. Use `-InstallPrerequisites` quando precisar instalar Python/FFmpeg via WinGet. Adicione `-InstallOllama` se o usuário quiser modelo local.
3. Use a `.venv` da instalação. Preserve preferências, biblioteca particular e resultados. Escolha uma pasta de saída com espaço e comece no modo Leve.
4. Depois de instalar, verifique novamente, abra o painel com `Iniciar.cmd` e confirme o nome do atalho e as dependências. Se a interface gráfica estiver indisponível, registre essa limitação.
5. Se houver um vídeo local de teste, siga [Fazer o primeiro corte](README.md#fazer-o-primeiro-corte) e confira a exportação. O usuário opera login e publicação no Studio da plataforma.

[Mapa do sistema](docs/ARQUITETURA.md) · [Guia de publicação](docs/PUBLICAR-NO-GITHUB.md)
## Desenvolvimento e testes

```sh
python -m unittest discover -s tests -v   # testes em tests/; requerem NumPy, não tkinter
```

Use a `.venv` criada pelo instalador. Não faça commit de `.env`, cookies, perfis de navegador, `preferencias.local.json`, bancos `*.sqlite3`, `models/`, `work/` ou `resultados/` (já estão no `.gitignore`).

## Regras de segurança (obrigatórias)

- **Nunca** faça commit de segredos: arquivos `.env*`, chaves de API, tokens, certificados ou dados pessoais.
- Não cole chaves reais em código, README, issues, PRs ou mensagens de commit.
- Se encontrar uma credencial real no repositório, pare e avise a pessoa responsável em vez de reutilizá-la.
- Não adicione dependências nem serviços externos sem uma issue que justifique.
- Não invente funcionalidades na documentação: descreva apenas o que o código faz.
