# Protocolo GitHub ↔ Google Drive

Objetivo: usar o GitHub para o que precisa de histórico e revisão, e o Drive para o que precisa de volume e compartilhamento, sem expor dados nem corromper o repositório.

## 1. Divisão de papéis

| | GitHub | Google Drive |
|---|---|---|
| Guarda | código, scripts, Markdown, notebooks limpos, CSV pequenos | PDFs, artigos, dados brutos, imagens, originais |
| Não recebe | binários grandes, dados pessoais, material de terceiros com direitos autorais, qualquer segredo | repositório `.git` vivo |

## 2. Regras

1. **Nunca clonar o repositório dentro de pasta sincronizada** (`G:\Meu Drive`, OneDrive). A sincronização corrompe o `.git`. Use, por exemplo, `C:\dev\TSREB`.
2. **O Git guarda o índice, não o dado.** Todo arquivo do Drive usado no projeto é registrado em `data/manifest.csv` (ID do Drive, SHA-256, fonte, data, nível de acesso).
3. **Compartilhamento no Drive sempre "Restrito".** Nunca "qualquer pessoa com o link" para material do projeto.
4. **`data/raw/` é ignorado pelo Git.** Os arquivos são baixados do Drive para lá apenas localmente.
5. **Segredos fora do repositório.** Credenciais em variável de ambiente ou gerenciador de segredos. Ver `.gitignore`.
6. **Material institucional restrito ou sigiloso não vai para contas pessoais de nuvem**, independentemente das medidas técnicas. Conferir a norma de salvaguarda aplicável antes de registrar qualquer coisa no manifesto.

## 3. Sincronização automática (opcional)

Só depois de o manifesto estar em uso:

- Conta de serviço do Google com papel de **Leitor**, compartilhada **apenas** com a pasta do projeto no Drive.
- Chave fora do repositório. Em GitHub Actions, preferir Workload Identity Federation a um JSON de chave de longa duração.
- O script baixa para `data/raw/` e roda `python scripts/verify_manifest.py`.

## 4. Configuração da conta GitHub (manual, em Settings)

- [ ] Repositório **privado**, salvo decisão explícita de publicar.
- [ ] Autenticação de dois fatores ou passkey na conta.
- [ ] Code security: *Secret scanning* e *Push protection* ativos.
- [ ] Proteção da branch principal: exigir pull request, bloquear force-push.
- [ ] Tokens de acesso: *fine-grained*, limitados a este repositório, com validade curta.

## 5. Fluxo de trabalho

1. Obter o arquivo no Drive → registrar linha no manifesto (preencher `sha256` com `sha256sum` ou `Get-FileHash`).
2. Trabalhar em branch → abrir pull request.
3. Rodar `python scripts/verify_manifest.py` antes de concluir análises.
