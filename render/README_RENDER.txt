
🚀 Como rodar no Render (plano grátis) como Background Worker

1. Crie um repositório no GitHub e envie todos esses arquivos.
2. No Render:
   - Novo Serviço → Background Worker
   - Conecte ao repositório
   - Build Command: pip install -r requirements.txt
   - Start Command: python bot.py
3. Em "Environment", adicione as variáveis:
   TELEGRAM_TOKEN=SEU_TOKEN
   CHAT_ID=SEU_CHAT_ID
4. Deploy → Manual Deploy → Deploy latest commit

Obs: Não precisa expor porta no Render pois este bot usa long polling.
