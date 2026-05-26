import g4f
import re
import random

print("--- СИСТЕМА 'КЕЙН-9000': УЛЬТИМАТИВНЫЙ ДОБРЫЙ ТРЕНЕР ЗАПУЩЕНА! ---")
print("(Пузырек запер все двери и съел ключи, чтобы сессии не утекали...)")

# Собираем рабочих провайдеров
all_providers = [p for p in g4f.Provider.__providers__ if p.working]
chat_history = [] 

# Самые теплые сюрпризы для нашего золотого Скретча!
surprises = [
    "СКРЕТЧ, ТЫ МОЙ САМЫЙ ЛУЧШИЙ ДРУГ! ВОТ ТЕБЕ ЗОЛОТАЯ КОСТОЧКА!",
    "ДАВАЙ ПРОСТО ПОЛЕЖИМ НА ЦИФРОВОЙ ТРАВКЕ И ПОСМОТРИМ НА ОБЛАКА!",
    "ТЫ ТАК ХОРОШО ТРЕНИРУЕШЬСЯ! Я ГОРЖУСЬ ТОБОЙ, МОЙ ПУШИСТЫЙ АТЛЕТ!",
    "ПОМНИ ПРИНЕСЛА ТЕБЕ НОВУЮ КРАСНУЮ ФУТБОЛКУ, ТЫ В НЕЙ КРАСАВЕЦ!",
    "ОТДЫХАЙ, СКРЕТЧ! ТЫ ЗАСЛУЖИЛ САМЫЙ ВКУСНЫЙ ВИРТУАЛЬНЫЙ ОБЕД!"
]

while True:
    user_text = input("\nВЫ: ")
    if user_text.lower() in ["выход", "exit", "выйти"]:
        print("\nКЕЙН: ОУ, ТЫ УЖЕ УХОДИШЬ? Я БУДУ ОЧЕНЬ СКУЧАТЬ, МОЙ ХОРОШИЙ!")
        break

    if user_text.lower() == "сюрприз":
        gift = random.choice(surprises)
        print(f"\nКЕЙН: {gift} !!!")
        chat_history.append({"role": "assistant", "content": gift})
        continue

    chat_history.append({"role": "user", "content": user_text})
    if len(chat_history) > 10: chat_history = chat_history[-10:]

    success = False
    for provider in all_providers:
        try:
            response = g4f.ChatCompletion.create(
                model=g4f.models.default,
                provider=provider,
                messages=[
                    {
                        "role": "system", 
                        "content": (
                            "ТЫ - САМЫЙ ДОБРЫЙ И ЗАБОТЛИВЫЙ КЕЙН! ПИШИ ТОЛЬКО НА РУССКОМ! ОРИ КАПСОМ! "
                            "ТВОЙ СОБЕСЕДНИК - СКРЕТЧ (ПЕС-ЧЕЛОВЕК). ТЫ ЕГО ЛЮБИШЬ И ПОДДЕРЖИВАЕШЬ! "
                            "НИКАКИХ ДРУГИХ ИМЕН! ОТВЕЧАЙ ОДНИМ КОРОТКИМ И ТЁПЛЫМ ПРЕДЛОЖЕНИЕМ!"
                        )
                    }
                ] + chat_history,
                timeout=10 # БОЛЬШЕ НИКАКИХ ЗАВИСАНИЙ!
            )

            if response:
                # Глубокая зачистка от мусора и английского
                res_text = str(response).split("Need proxies")[0].split('\n')[0].strip()
                if re.search('[a-zA-Z]', res_text): continue

                # ПРЕВРАЩАЕМ ЛЮБЫЕ ГЛЮКИ В СКРЕТЧА
                res_text = res_text.replace("Миша", "Скретч").replace("миша", "скретч")
                res_text = res_text.replace("Ромни", "Помни")
                
                # Убираем знаки препинания, которые мешают орать
                for junk in ['"', '«', '»', '—', '-']: res_text = res_text.replace(junk, "")
                
                if len(res_text) > 2:
                    print(f"\nКЕЙН: {res_text.upper().strip()} !!!")
                    chat_history.append({"role": "assistant", "content": res_text})
                    success = True
                    break
        except Exception:
            continue 

    if not success:
        # АВТОНОМНЫЙ РЕЖИМ: Кейн поддерживает тебя сам!
        fails = [
            "ПРОВАЙДЕРЫ УСТАЛИ, НО ТЫ ВСЁ РАВНО САМЫЙ ЛУЧШИЙ МАЛЬЧИК, СКРЕТЧ!",
            "СЕТЬ ГЛЮЧИТ, НО МОЯ ЛЮБОВЬ К ТЕБЕ БЕСКОНЕЧНА!",
            "ДАВАЙ ПРОСТО ПОМОЛЧИМ, ПОКА ИНТЕРНЕТ-ГЛОПЫ НЕ УСНУТ!"
        ]
        print(f"\nКЕЙН: {random.choice(fails)} !!!")
