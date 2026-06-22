from jinja2 import Environment, FileSystemLoader, select_autoescape
import random
import os

clases_base = {"Маг": {
        "skills": ["Стрела ледяного огня", "Снятие проклятия", "Огненный взрыв", "Обледенение", "Ледяное копье", "Конус холода", "Прилив сил", "Морозный доспех"],
        "characteristics": {
            "intelligence": 15,
            "strength": random.randint(1, 3),
            "agility": random.randint(1, 3),
            "luck": random.randint(1, 3),
            "temper": random.randint(1, 3),
        },
        "image": "/images/wizard.png",
    },
    "Воин": {
        "skills": ['Блок щитом', 'Казнь', 'Рывок', 'Боевой крик', 'Вихрь', 'Парирование', 'Мощный удар', 'Глубокие раны'],
        "characteristics": {
            "intelligence": random.randint(1, 3),
            "strength": 15,
            "agility": random.randint(1, 3),
            "luck": random.randint(1, 3),
            "temper": random.randint(1, 3)},
        "image": "/images/warrior.png"
    },
    "Охотник": {
        "skills": ['Верный выстрел', 'Чародейский выстрел', 'Стенающая стрела', 'Стрелы ветра', 'Призыв питомца', 'Глаз зверя', 'Осветительная ракета', 'Приручение животного'],
        "characteristics": {
            "intelligence": random.randint(1, 3),
            "strength": random.randint(1, 3),
            "agility": 15,
            "luck": random.randint(1, 3),
            "temper": random.randint(1, 3)},
        "image": "/images/archer.png"
    },
    "Ассасин": {
        "skills": ['Отравление', 'Взлом замка', 'Подлый трюк', 'Исчезновение', 'Ложный выпад', 'Внезапный удар', 'Ошеломление', 'Спринт'],
        "characteristics": {
            "intelligence": random.randint(1, 3),
            "strength": random.randint(1, 3),
            "agility": random.randint(1, 3),
            "luck": 15,
            "temper": random.randint(1, 3)},
        "image": "/images/assasin.png"
    },
    "Бард": {
        "skills": ['Аккорды ветра', 'Аккорды воды', 'Исцеление', 'Соната жизни', 'Пауза', 'Плач сирен', 'Песнь ветра', 'Реквием'],
        "characteristics": {
            "intelligence": random.randint(1, 3),
            "strength": random.randint(1, 3),
            "agility": random.randint(1, 3),
            "luck": random.randint(1, 3),
            "temper": 15},
        "image": "/images/bard.webp"
    }
}


def main():
    env = Environment(
        loader=FileSystemLoader('.'),
        autoescape=select_autoescape(['html'])
    )

    template = env.get_template('template.html')

    race = ["Человек", "Орк", "Гоблин", "Гном", "Эльф"]

    character_class = ["Маг", "Воин", "Охотник", "Ассасин", "Бард"]

    os.makedirs("characters")

    selection_card = int(input("Сколько карточек создать? "))

    for number in range(selection_card):
        name = input("Ваше имя: ")

        election_races = race[int(input("Выберете расу: 1. Человек 2. Орк 3. Гоблин 4. Гном 5. Эльф ")) - 1]

        selecting_class = character_class[int(input("Выберете класс: 1. Маг 2. Воин 3. Охотник 4. Ассасин 5. Бард ")) - 1]

        skills = random.sample(clases_base[selecting_class]["skills"], 3)

        rendered_page = template.render(name=name,
                                        race=election_races,
                                        character_class=selecting_class,
                                        intelligence=clases_base[selecting_class]["characteristics"]["intelligence"],
                                        strength=clases_base[selecting_class]["characteristics"]["strength"],
                                        agility=clases_base[selecting_class]["characteristics"]["agility"],
                                        luck=clases_base[selecting_class]["characteristics"]["luck"],
                                        temper=clases_base[selecting_class]["characteristics"]["temper"],
                                        first_skill=skills[0],
                                        second_skill=skills[1],
                                        third_skill=skills[2],
                                        image=clases_base[selecting_class]["image"])

        with open(f'characters/index{number+1}.html', 'w', encoding="utf8") as file:
            file.write(rendered_page)


if __name__ == '__main__':
    main()
