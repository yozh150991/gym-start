# anim3d — конвеєр 3D-анімацій вправ «Старт у залі»

Тут лежить усе, щоб відтворити анатомічні анімації вправ (`anim/*.mp4` у застосунку): модель, скрипти, правила.
**Перед будь-якою зміною прочитай `RULES.md`.** Там зібрані правила рухів і всі вже знайдені помилки з причинами.
`NOTES.md` — робочий журнал (історія рішень по днях; абсолютні шляхи там зі старого середовища `/home/claude/work/an`).

## Що потрібно

- Python 3.13 і Blender як модуль: `pip install bpy==5.3.0` (рендер Cycles на CPU), `numpy`, `Pillow`.
- `ffmpeg` і ImageMagick (`convert`).
- Модель `anat.blend` (52 МБ) і `za/za_muscles.npz` (39 МБ) лежать у репозиторії звичайними файлами (Git LFS через проксі недоступний).

## Структура (усе в одній папці: скрипти шукають файли поруч із собою)

| Файл | Що це |
|---|---|
| `anat.blend` | головна модель: тіло, м'язи Z-Anatomy, голова, риг; виправлені ваги коліна |
| `model.json` | назви частин мешу, суглоби, колір шкіри |
| `headref/` | голова користувача: `head.json` і текстури, потрібні для `prep.py` і `build_an.py` |
| `ex_an.py` | рушій поз: IK рук і ніг, хват, підсвітка м'язів, рендер; містить 10 перших вправ |
| `ex_more.py` | решта вправ (`@ex def ...`) і помічники: штанга, гантель, лава, стійка, килимок тощо |
| `scene_an.py` | окрема сцена для тяги нижнього блоку сидячи |
| `collide.py` | перевірка зіткнень (`OPT {"check":1}`) |
| `prod.py` / `assemble.py` | рендер наступних N кадрів (з відновленням) / збирання MP4+GIF |
| `qslice.sh`, `kslice.sh` | черги перерендеру (`regrip.txt`, `kneefix.txt`): одна порція за виклик |
| `prev.sh`, `rend.sh`, `batch.sh` | швидкий прев'ю / рендер однієї вправи порціями / повний рендер |
| `tools/` | `fixknee.py`, `jointw.py`, `kneew.py`, `restpalm.py`, `twscan.sh` (див. `RULES.md`) |
| `prep.py`, `build_an.py`, `za_export.py`, `za_reg.py` | побудова моделі з першоджерел (див. нижче) |
| `bg.png`, `ps41.txt`, `ps25.txt` | тло кадру; 41 (25 для планки) значення фази руху |

## Основні команди (з цієї папки; Python завжди з `-I`)

```bash
# перевірка зіткнень вправи в кількох фазах руху (шлях до моделі абсолютний)
python3 -I ex_an.py $PWD/anat.blend chk bench_press 0,0.25,0.5,0.75,1 12 '{"check":1}'
# прев'ю кількох кадрів -> b1/bench_press_prev.png
./prev.sh bench_press "0,0.5,1" 12
# крупний план лівої кисті
python3 -I ex_an.py $PWD/anat.blend b1/x bench_press 0.5 12 '{"camhand":[0.2,-0.25,-0.1]}'
# рендер 9 наступних кадрів (повторювати до 41), потім збирання
python3 -I prod.py bench_press 9
python3 -I assemble.py prod/bench_press bench_press ps41.txt "out/Жим штанги лежачи"
# зберегти позовану сцену як .blend (щоб підправити руками в Blender)
python3 -I ex_an.py $PWD/anat.blend b1 bench_press 1.0 24 '{"save":"/abs/path/pose.blend"}'
```

Корисні ключі OPT: `check`, `camhand` + `hlens`, `cam`, `camd`, `hide`, `ka` (друк осі кулака), `adbg` (друк повороту передпліччя),
`save`, `devmax`, `pronfix`, а також параметри окремих вправ (див. код).

## Нова вправа

1. Додай `@ex def назва():` в `ex_more.py`. Вона має задати обладнання, `activate(основні, допоміжні)`
   і повернути `dict(F=, pose=, update=, cam=)`.
2. Пройди чекліст `RULES.md`: `bar=` для кожного грифа чи ручки, напрям стопи, пронація, підйом руки через `via`,
   перевірка зіткнень, крупні плани.
3. Відрендер, збери, перевір на стрибки, а потім додай у застосунок (розд. 7 `RULES.md`).

## Перебудова моделі з першоджерел (потрібно рідко)

1. Z-Anatomy: <https://github.com/Z-Anatomy/models-of-human-anatomy> (CC BY-SA 4.0). Шаблон `Startup.blend` →
   `za_export.py` → `za/za_muscles.npz`. BodyParts3D (CC BY-SA 2.1 JP): <https://github.com/Kevin-Mattheus-Moerman/BodyParts3D> → `assets/BodyParts3D_data` (1.3 ГБ, у репозиторій не входить). Готовий експорт м'язів Z-Anatomy вже лежить у `za/` (`za_reg.py` має абсолютні шляхи старого середовища — підправ).
2. `python3 -I prep.py <BodyParts3D_data> .` → `model.npz`, `model.json` (~5 хв).
3. `python3 -I build_an.py .` → `anat.blend`.
4. **`python3 -I tools/fixknee.py $PWD/anat.blend $PWD/anat.blend`** — без цього коліна знову зламаються.

## Ліцензії

М'язи взято із Z-Anatomy (CC BY-SA 4.0), вони походять від BodyParts3D © The Database Center for Life Science (CC BY-SA 2.1 JP).
Похідна модель поширюється на тих самих умовах, із зазначенням авторства. Голова — модель користувача на основі MakeHuman.
