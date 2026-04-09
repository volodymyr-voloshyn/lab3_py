import asyncio 
import time    
import re      
from googletrans import Translator, LANGUAGES 

# Функція перекладу (АСИНХРОННА)
async def TransLate(text: str, lang: str):
    try:
        async with Translator() as translator: 
            lang_code = await CodeLang(lang)   
            result = await translator.translate(text, dest=lang_code) 
            return result.text  
    except Exception as e:
        return f"Помилка перекладу: {e}"

# Функція визначення мови (АСИНХРОННА)
async def LangDetect(txt: str):
    try:
        async with Translator() as translator:
            result = await translator.detect(txt) 
            return result.lang, result.confidence 
    except Exception as e:
        return f"Помилка визначення мови: {e}", None

#Функція визначення коду або назви мови
async def CodeLang(lang: str):
    lang = lang.lower() 

    if lang in LANGUAGES: 
        return lang

    for code, name in LANGUAGES.items(): # перебір усіх мов у словнику
        if name.lower() == lang:
            return code

    raise ValueError("Мова не знайдена")

async def main():

    file_name = "text.txt"
    target_lang = "fr"
    try:
        with open(file_name, "r", encoding="utf-8") as f:
            txt = f.read() 
    except Exception as e:
        print(f"Помилка читання файлу: {e}")
        return

    print(f"\nІм'я файлу: {file_name}")
    print(f"Кількість символів: {len(txt)}")

    TxtList = re.split(r'[.!?]+', txt) #розбиття тексту на речення за допомогою рег.виразу
    TxtList = [s.strip() for s in TxtList if s.strip()] 

    print(f"Кількість речень: {len(TxtList)}")
    # СИНХРОННИЙ 
    start_time = time.time()
    lang_detected, confidence = await LangDetect(txt) #визнач. мови тексту
    translated_text = await TransLate(txt, target_lang)   #переклад всього тексту
    end_time = time.time()
    print("\nСИНХРОННИЙ РЕЖИМ")
    print(f"Мова оригіналу: {LANGUAGES.get(lang_detected)}")
    print(f"Код мови: {lang_detected}")
    print(f"Confidence: {confidence}")
    print("\nОригінальний текст:")
    print(txt)
    print("\nМова перекладу:", LANGUAGES.get(target_lang))
    print("Код мови перекладу:", target_lang)
    print("\nПереклад:")
    print(translated_text)
    print(f"\nЧас виконання (синхронний): {end_time - start_time:.4f} секунд")
    # АСИНХРОННИЙ (одночасно переклад речень)
    start_async = time.time()
    tasks = [TransLate(sentence, target_lang) for sentence in TxtList] # ств. списку асинхрон. задач для кожного речення
    results = await asyncio.gather(*tasks) # одночасне виконання всіх перекладів
    end_async = time.time()
    print("\nАСИНХРОННИЙ РЕЖИМ")
    print(" ".join(results)) # об'єднання перекладених речень в 1 текст
    print(f"\nЧас виконання (асинхронний): {end_async - start_async:.4f} секунд")

if __name__ == "__main__":
    asyncio.run(main()) # запуск асинхронної головної функції

