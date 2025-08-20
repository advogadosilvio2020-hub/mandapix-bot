# Telegram Bot — Render (Background Worker)

Bot mínimo usando **python-telegram-bot** (v20) para rodar como **Background Worker** no **Render**.
Evita erros de porta e de múltiplos pollings.

## Arquivos
- `main.py` — código do bot com `/start` e `/stop` (apenas ADMIN).
- `requirements.txt` — dependências.
- `render.yaml` — blueprint para criar o serviço como **worker** (Starter).
- `.gitignore` — básico.

## Variáveis de ambiente
- `TELEGRAM_TOKEN`: token do BotFather.
- `ADMIN_ID`: seu user_id (inteiro) para poder usar `/stop`.

## Deploy (duas opções)
**A) Blueprint**
1. Suba este repo no GitHub.
2. No Render: *New → Blueprint* → aponte para este repo → ele lê `render.yaml`.

**B) Manual**
1. New → **Background Worker**.
2. Build Command: `pip install -r requirements.txt`
3. Start Command: `python main.py`
4. Instance Type: **Starter**
5. Configure `TELEGRAM_TOKEN` e `ADMIN_ID`.
6. Deploy.

## Observações
- No início, o bot faz `delete_webhook(drop_pending_updates=True)` para garantir ambiente limpo.
- Não execute o mesmo token em outro local/serviço ao mesmo tempo para evitar `409 Conflict`.
