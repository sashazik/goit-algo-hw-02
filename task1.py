import queue
import time
import random

# Створити чергу заявок
request_queue = queue.Queue()
request_id_counter = 0

def generate_request():
    """Створює нову заявку та додає її до черги."""
    global request_id_counter
    request_id_counter += 1
    # Імітуємо дані заявки
    request_data = f"Заявка #{request_id_counter}"
    request_queue.put(request_data)
    print(f"--> Згенеровано та додано: {request_data}")

def process_request():
    """Обробляє заявку, видаляючи її з черги."""
    if not request_queue.empty():
        # Отримуємо заявку з черги (FIFO)
        current_request = request_queue.get()
        print(f"<-- Обробляється: {current_request}")
        # Імітація часу обробки
        time.sleep(1)
        print(f"    (Готово: {current_request})")
    else:
        print("Черга пуста. Очікування нових заявок...")

def main():
    print("Система запущена. Натисніть Ctrl+C для виходу.")
    try:
        while True:
            # Імітуємо ймовірність появи нової заявки
            if random.random() > 0.3:  # 70% шанс створення заявки
                generate_request()
            
            # Імітуємо ймовірність обробки
            if random.random() > 0.4:  # 60% шанс обробки
                process_request()
            
            time.sleep(1.5) # Пауза між ітераціями
            print("-" * 20)

    except KeyboardInterrupt:
        print("\nРоботу завершено.")

if __name__ == "__main__":
    main()