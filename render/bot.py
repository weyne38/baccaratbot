import os
# bot.py
import time
import datetime
from analyzer import load_history, heuristic_signal, MarkovPredictor, SimpleMLPredictor
from sender import TelegramSender
import csv, os

# Paths (relative)
CSV_BACCARAT = "data/history_baccarat.csv"
CSV_BACBO = "data/history_bacbo.csv"
LOG_FILE = "signals_log.csv"

# -- PLEASE EDIT these two values BEFORE running --
TELE_TOKEN = os.getenv("TELE_TOKEN")
TELE_CHAT_ID = os.getenv("TELE_CHAT_ID")  # canais/grupos costumam começar com -100

# Function to log signals
def log_signal(signal_data):
    new_file = not os.path.exists(LOG_FILE)
    with open(LOG_FILE, "a", newline="") as f:
        w = csv.writer(f)
        if new_file:
            w.writerow(["timestamp","game","signal","score","reason","markov_p","ml_p"])
        w.writerow([
            signal_data["timestamp"],
            signal_data["game"],
            signal_data["signal"],
            f"{signal_data['score']:.2f}",
            signal_data["reason"],
            f"{signal_data['markov_p']:.2f}",
            f"{signal_data['ml_p']:.2f}"
        ])

def format_message(game, sig, score, reason, m_prob, ml_prob):
    now = datetime.datetime.now().strftime("%d/%m/%Y %H:%M")
    emoji_map = {"P": "🟦 Player", "B": "🟥 Banker", "T": "🟩 Tie"}
    entrada = emoji_map.get(sig, "❓ Desconhecido")
    title = "BACCARAT" if game == "baccarat" else "BAC BO"
    text = (
        f"🎯 *SINAL {title}*\n"
        f"⏰ {now}\n"
        f"🎲 Entrada: {entrada}\n"
        f"📊 Score: {score:.2f}\n"
        f"📌 Estratégia: {reason}\n"
        f"📈 Markov Prob: {m_prob:.2f} | ML Prob: {ml_prob:.2f}\n"
        "⚠️ Apostar na próxima rodada"
    )
    return text

def process_game(game_name, csv_path, sender, markov, ml, cooldown_tracker, poll_interval):
    history = load_history(csv_path)
    if len(history) < 5:
        return  # not enough data yet
    # train/update models (separate instances can be used, here reused)
    markov.train(history)
    ml.train(history)

    h = heuristic_signal(history, n=3)
    m_label, m_prob = markov.predict(history[-1])
    ml_label, ml_prob = ml.predict(history[-3:])

    votes = {}
    for s in [h.get("signal"), m_label, ml_label]:
        if s is None: continue
        votes[s] = votes.get(s, 0) + 1
    if votes:
        chosen = max(votes.items(), key=lambda x: x[1])[0]
        score = votes[chosen] / 3.0
    else:
        chosen = None
        score = 0.0

    # cooldown per game to avoid spam
    now = time.time()
    last = cooldown_tracker.get(game_name, 0)
    cooldown = 15  # seconds

    print(f"[{game_name}] signal -> {chosen} (score {score:.2f})")

    if chosen and score >= 0.6 and (now - last) > cooldown:
        msg = format_message(game_name, chosen, score, h.get("reason","-"), m_prob or 0.0, ml_prob or 0.0)
        sent = sender.send(msg)
        if sent:
            print(f"📤 Sinal {game_name} enviado ao Telegram.")
            log_signal({
                "timestamp": datetime.datetime.now().isoformat(),
                "game": game_name,
                "signal": chosen,
                "score": score,
                "reason": h.get("reason","-"),
                "markov_p": m_prob or 0.0,
                "ml_p": ml_prob or 0.0
            })
            cooldown_tracker[game_name] = now

def main_loop(poll_interval=5):
    if TELE_TOKEN.startswith("COLOCA") or TELE_CHAT_ID.startswith("COLOCA"):
        print("ERRO: Edite 'TELE_TOKEN' e 'TELE_CHAT_ID' em bot.py antes de correr.")
        return

    sender = TelegramSender(TELE_TOKEN, TELE_CHAT_ID)
    markov = MarkovPredictor()
    ml = SimpleMLPredictor(k=3)
    cooldown_tracker = {}

    print("Robô iniciado. Aguardando sinais...")
    while True:
        try:
            process_game("baccarat", CSV_BACCARAT, sender, markov, ml, cooldown_tracker, poll_interval)
            process_game("bacbo", CSV_BACBO, sender, markov, ml, cooldown_tracker, poll_interval)
            time.sleep(poll_interval)
        except KeyboardInterrupt:
            print("Interrompido pelo utilizador.")
            break
        except Exception as e:
            print("Erro no loop principal:", e)
            time.sleep(poll_interval)

if __name__ == "__main__":
    main_loop()
