Pacote: Baccarat + Bac Bo - Robô de Sinais (pronto para Telegram)
Gerado em: 2025-08-08T22:45:06.704229

Conteúdo do pacote:
- bot.py            -> robô principal (colocar TOKEN e CHAT_ID)
- analyzer.py       -> funções de análise e predição (heurística, Markov, ML)
- sender.py         -> envia mensagens para Telegram (usa requests)
- simulator.py      -> gera dados de teste em data/history_baccarat.csv e data/history_bacbo.csv
- data/             -> pasta com históricos gerados (exemplos)
- signals_log.csv   -> arquivo criado automaticamente para registar sinais enviados
- requirements.txt  -> dependências

Instruções rápidas:
1) Instala o Python 3.9+ e cria um ambiente virtual (recomendado).
   python -m venv venv
   source venv/bin/activate   (Linux/Mac)  ou  venv\Scripts\activate (Windows)

2) Instala dependências:
   pip install -r requirements.txt

3) Gera histórico de teste (opcional):
   python simulator.py

4) Edita o ficheiro bot.py:
   - Coloca o teu TELE_TOKEN (token do BotFather) na variável TELE_TOKEN
   - Coloca o TELE_CHAT_ID do teu canal/grupo em TELE_CHAT_ID

   Nota: Para obter o chat_id, adiciona o bot ao canal/grupo como administrador e usa:
   https://api.telegram.org/bot<SEU_TOKEN>/getUpdates
   ou utiliza o bot @RawDataBot para descobrir o chat_id.

5) Executa o robô:
   python bot.py

6) Verifica a sala do Telegram para sinais. Os sinais enviados serão gravados em signals_log.csv

Segurança e avisos:
- Testa primeiro com o simulador. Este sistema é educativo; apostar envolve risco.
- Martingale e staking agressivo NÃO são implementados por padrão. Usa gestão de banca.
- Não utilize em plataformas que proíbam automação.

Se precisares, posso ajudar a configurar o TELE_TOKEN/CHAT_ID passo-a-passo.
