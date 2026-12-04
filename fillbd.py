import random
from datetime import datetime, timedelta
from database import Database
LIMIT = 10

def generate(db):
    db.clear_all()
    pump_time = random.randint(3, 8)
    db.set_settings(pump_time, LIMIT)

    moment = datetime.now() - timedelta(days=2)
    tank_here = False
    count = 0
    while count < 60:
        moment += timedelta(minutes=random.randint(5, 60))
        stamp = moment.strftime("%d.%m.%Y %H:%M:%S")

        if random.random() < 0.35:
            tank_here = not tank_here

        dist = random.randint(2, LIMIT - 1) if tank_here else random.randint(LIMIT + 5, 40)
        m_id = db.save_measurement(dist, 1 if tank_here else 0, stamp)

        if tank_here and random.random() < 0.5:
            manual = random.random() < 0.3
            mode = "ручной" if manual else "авто"
            sec = random.randint(1, 10) if manual else pump_time
            db.save_dispense(m_id, mode, sec, stamp)
            db.log(f"налив {sec} сек, режим {mode}", stamp)
        count += 1

if __name__ == "__main__":
    base = Database()
    generate(base)
    print("Данные сгенерированы")
    print("Время налива:", base.load_settings()[0], "сек")
    print("Наливов:", base.dispense_count(), "| насос работал:", base.pump_total(), "сек")
    print("Последние записи журнала:")
    for t, text in base.get_log():
        print(" ", t, "-", text)