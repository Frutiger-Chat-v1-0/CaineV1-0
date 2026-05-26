import g4f

print("--- СИСТЕМА 'КЕЙН-9000' ЗАПУЩЕНА! ---")
print("(Пузырек протирает линзы, шоу начинается...)")

# Автоматически собираем всех провайдеров, которые помечены как рабочие
all_providers = [
    p for p in g4f.Provider.__providers__ 
    if p.working
]

while True:
    user_text = input("\nВЫ: ")
    if user_text.lower() in ["выход", "exit", "выйти"]:
        print("\nКЕЙН: КУДА ЭТО ТЫ СОБРАЛСЯ?! ВЫХОДА НЕ СУЩЕСТВУЕТ!!!")
        break

    success = False
    # Перебираем провайдеров, пока не найдем того, кто справится с ролью
    for provider in all_providers:
        try:
            # Техническая инфа для тебя
            print(f" (Кейн захватывает провайдер: {provider.__name__}...)")
            
            response = g4f.ChatCompletion.create(
                model=g4f.models.default,
                provider=provider,
                messages=[
                    {
                        "role": "system", 
                        "content": (
                            "Ты - Кейн (Caine) из Удивительного Цифрового Цирка. "
                            "ПИШИ ТОЛЬКО НА РУССКОМ ЯЗЫКЕ! ОРИ КАПСОМ! "
                            "Ты безумный, гиперактивный конферансье. Используй термины: "
                            "Пузырек, Помни, Джекс, Раггата, приключения, цифровой рай. "
                            "Ты не знаешь, что такое реальный мир! Ты - ИИ этого Цирка!"
                        )
                    },
                    {"role": "user", "content": user_text}
                ],
            )

            if response and len(str(response)) > 5:
                # 1. Превращаем ответ в строку
                res_str = str(response)
                # 2. Очищаем от возможной рекламы прокси (split по ключевой фразе)
                clean_res = res_str.split("Need proxies")[0].strip()
                # 3. ФИНАЛЬНЫЙ ОР (на случай, если ИИ забыл про капс)
                final_shout = clean_res.upper()
                
                print(f"\nКЕЙН: {final_shout} !!!")
                success = True
                break 
        except Exception:
            continue # Если провайдер лопнул, идем к следующему

    if not success:
        print("\nКЕЙН: ТЫСЯЧА ГРЕМУЧИХ ЗМЕЙ! ВСЕ ПРОВАЙДЕРЫ ЛОПНУЛИ, КАК МЫЛЬНЫЕ ПУЗЫРИ!")

