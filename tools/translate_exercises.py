#!/usr/bin/env python3
"""
Переклад бібліотеки вправ «Старт у залі» (exercises.json) на українську, польську та англійську
через Claude Code у режимі без діалогу (`claude -p`). Витрачає ЛІМІТИ ПІДПИСКИ Claude (Pro/Max),
а не API-ключ: перед запуском один раз увійди в Claude Code (`claude`, потім /login).

Результат — файли перекладу поруч з exercises.json:
    i18n/exercises.uk.json   i18n/exercises.pl.json   i18n/exercises.en.json
Формат: {"v":1,"lang":"pl","items":{"<id вправи>":{"n":"назва","i":["крок 1","крок 2",...]}}}
У файлі мови L лежать лише вправи, у яких мова оригіналу інша (у базі 873 англійські й 7 українських),
тож exercises.en.json маленький.

Запуск (з кореня репозиторію):
    python3 tools/translate_exercises.py                 # усі мови, усі вправи
    python3 tools/translate_exercises.py --limit 20      # спершу спробувати на 20 вправах
    python3 tools/translate_exercises.py --check         # лише показати, скільки вже перекладено
    python3 tools/translate_exercises.py --redo ID1,ID2  # перекласти ці вправи ще раз

Переривати можна будь-коли (Ctrl+C) — прогрес зберігається після кожного пакета, наступний
запуск продовжить з місця зупинки. Якщо скінчився ліміт підписки, скрипт зупиниться сам:
просто запусти його знову, коли ліміт відновиться.
Потрібно: Python 3.8+, Claude Code у PATH (`claude --version`). Сторонніх бібліотек не треба.
"""
import argparse, json, os, re, shutil, subprocess, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LANGS = {"uk": "Ukrainian", "pl": "Polish", "en": "English"}

SYSTEM = """You translate gym exercise names and step-by-step instructions for a fitness app.
Reply with ONE JSON object and nothing else: no prose, no markdown fences.

Rules for every target language:
- Keep the meaning, every safety detail, numbers, angles and repetitions exactly. Do not add or drop advice.
- Keep the SAME number of steps as the source, in the same order: step N translates step N.
- Instructions: second person singular, imperative, plain and short ("Lie on the bench" -> "Ляж на лаву" / "Połóż się na ławce").
- Exercise names: the natural name a gym coach in that language would use, not a word-by-word calque.
  Keep established loanwords (e.g. "Arnold press" -> "жим Арнольда" / "wyciskanie Arnolda"). Capitalise only the first word.
- Ukrainian: modern Ukrainian (not Russian forms), apostrophe as ʼ. Terms: barbell=штанга, dumbbell=гантель, kettlebell=гиря,
  cable=блок, machine=тренажер, bench=лава, rep=повторення, set=підхід, bench press=жим лежачи, deadlift=станова тяга,
  squat=присідання, lunge=випад, row=тяга, curl=згинання, raise=підйом, fly=розведення, crunch=скручування.
- Polish: gym terminology used in Poland. Terms: barbell=sztanga, dumbbell=hantla/hantle, kettlebell=kettlebell,
  cable=wyciąg, machine=maszyna, bench=ławka, rep=powtórzenie, set=seria, bench press=wyciskanie sztangi na ławce płaskiej,
  deadlift=martwy ciąg, squat=przysiad, lunge=wykrok, row=wiosłowanie, curl=uginanie, raise=unoszenie, fly=rozpiętki, crunch=spięcie brzucha.
- English: standard gym English.
"""

PROMPT = """Translate each exercise below into: {targets}.
Return exactly this JSON shape (all ids, all listed languages):
{{"<id>": {{"<lang code>": {{"n": "<name>", "i": ["<step 1>", "<step 2>", ...]}}, ...}}, ...}}
Language codes: {codes}.

Exercises (source language: {src}):
{payload}
"""

CYR = re.compile(r"[А-Яа-яІіЇїЄєҐґ]")
POLISH_CHARS = re.compile(r"[ąćęłńóśźżĄĆĘŁŃÓŚŹŻ]")


def src_lang(ex):
    text = ex.get("name", "") + " " + " ".join(ex.get("ins") or [])
    return "uk" if CYR.search(text) else "en"


def load_json(p, default):
    try:
        return json.loads(Path(p).read_text(encoding="utf-8"))
    except FileNotFoundError:
        return default


def save_atomic(p, data):
    p = Path(p); p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix(p.suffix + ".tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    os.replace(tmp, p)


def valid(entry, ex, lang):
    """Перевірка одного перекладу: є назва, стільки ж кроків, правильна абетка."""
    if not isinstance(entry, dict): return "немає запису"
    n, ins = entry.get("n"), entry.get("i")
    if not isinstance(n, str) or not n.strip(): return "порожня назва"
    src_ins = ex.get("ins") or []
    if not isinstance(ins, list) or any(not isinstance(x, str) for x in ins): return "кроки не список рядків"
    if len(ins) != len(src_ins): return f"кроків {len(ins)} замість {len(src_ins)}"
    # порожній крок допустимий лише там, де він порожній і в оригіналі
    if any(not x.strip() and s.strip() for x, s in zip(ins, src_ins)): return "кроки не список рядків"
    text = n + " " + " ".join(ins)
    if lang == "uk" and not CYR.search(text): return "не кирилиця"
    if lang in ("pl", "en") and CYR.search(text): return "кирилиця в латинському перекладі"
    if lang == "pl" and len(text) > 120 and not POLISH_CHARS.search(text): return "схоже, не польська"
    return None


def extract_json(text):
    text = text.strip()
    m = re.search(r"```(?:json)?\s*(.*?)```", text, re.S)
    if m: text = m.group(1).strip()
    a, b = text.find("{"), text.rfind("}")
    if a < 0 or b < a: raise ValueError("у відповіді немає JSON")
    return json.loads(text[a:b + 1])


class LimitReached(Exception):
    pass


LIMIT_RE = re.compile(r"usage limit|rate limit|limit reached|out of (extra )?usage|5-hour limit|weekly limit|try again (at|later)", re.I)


def call_claude(prompt, args):
    cmd = [args.claude, "-p", "--output-format", "json", "--model", args.model, "--tools", "",
           "--max-turns", "1", "--no-session-persistence", "--system-prompt", SYSTEM]
    env = dict(os.environ)
    if not args.keep_api_key:
        # Інакше Claude Code візьме API-ключ і списуватиме гроші з нього, а не ліміти підписки.
        env.pop("ANTHROPIC_API_KEY", None)
    try:
        r = subprocess.run(cmd, input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=args.timeout, env=env)
    except subprocess.TimeoutExpired:
        raise RuntimeError(f"Claude Code не відповів за {args.timeout} с")
    out, err = r.stdout.strip(), r.stderr.strip()
    try:
        obj = json.loads(out)
    except json.JSONDecodeError:
        if LIMIT_RE.search(out + " " + err): raise LimitReached((out or err)[:300])
        raise RuntimeError(f"незрозуміла відповідь CLI (код {r.returncode}): {(err or out)[:300]}")
    result = obj.get("result") or ""
    if obj.get("is_error") or r.returncode != 0:
        if LIMIT_RE.search(str(result) + " " + err): raise LimitReached(str(result)[:300])
        raise RuntimeError(f"помилка Claude Code: {str(result or err)[:300]}")
    return result, obj.get("total_cost_usd")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--exercises", default=str(ROOT / "exercises.json"))
    ap.add_argument("--out", default=str(ROOT / "i18n"))
    ap.add_argument("--langs", default="uk,pl,en", help="мови через кому (uk,pl,en)")
    ap.add_argument("--batch", type=int, default=8, help="вправ за один виклик (менше — надійніше)")
    ap.add_argument("--model", default="sonnet", help="модель Claude Code: sonnet / opus / haiku")
    ap.add_argument("--limit", type=int, default=0, help="перекласти лише N вправ (для проби)")
    ap.add_argument("--redo", default="", help="id вправ через кому, які перекласти наново")
    ap.add_argument("--pause", type=float, default=2.0, help="пауза між викликами, с")
    ap.add_argument("--timeout", type=int, default=600)
    ap.add_argument("--tries", type=int, default=3, help="спроб на вправу, якщо переклад не пройшов перевірку")
    ap.add_argument("--claude", default="claude", help="шлях до Claude Code CLI")
    ap.add_argument("--keep-api-key", action="store_true", help="не прибирати ANTHROPIC_API_KEY (тоді платиш за API)")
    ap.add_argument("--check", action="store_true", help="лише показати прогрес")
    args = ap.parse_args()

    langs = [l.strip() for l in args.langs.split(",") if l.strip()]
    bad = [l for l in langs if l not in LANGS]
    if bad: sys.exit(f"Невідомі мови: {bad}. Можна: {', '.join(LANGS)}")
    exercises = json.loads(Path(args.exercises).read_text(encoding="utf-8"))
    by_id = {e["id"]: e for e in exercises}
    files = {l: Path(args.out) / f"exercises.{l}.json" for l in langs}
    data = {l: load_json(files[l], {"v": 1, "lang": l, "items": {}}) for l in langs}
    for l in langs:  # прибрати переклади вправ, яких уже немає в базі
        data[l]["items"] = {k: v for k, v in data[l]["items"].items() if k in by_id}
    redo = {x.strip() for x in args.redo.split(",") if x.strip()}
    for l in langs:
        for i in redo: data[l]["items"].pop(i, None)

    def todo_langs(ex):
        src = src_lang(ex)
        return [l for l in langs if l != src and ex["id"] not in data[l]["items"]]

    def report():
        for l in langs:
            need = sum(1 for e in exercises if src_lang(e) != l)
            print(f"  {l}: {len(data[l]['items'])} з {need}")

    pending = [e for e in exercises if todo_langs(e)]
    if args.limit: pending = pending[:args.limit]
    print(f"Вправ у базі: {len(exercises)}. Ще перекласти: {len(pending)}.")
    report()
    if args.check or not pending: return
    if not shutil.which(args.claude):
        sys.exit("Не знайдено Claude Code (`claude`). Встанови його й увійди: https://code.claude.com/docs/en/setup")

    attempts, failed, cost, t0 = {}, {}, 0.0, time.time()
    queue = list(pending)
    try:
        while queue:
            # пакет з однаковою мовою оригіналу й однаковим набором цільових мов
            head = queue[0]; key = (src_lang(head), tuple(todo_langs(head)))
            batch = [e for e in queue if (src_lang(e), tuple(todo_langs(e))) == key][:args.batch]
            for e in batch: queue.remove(e)
            src, targets = key
            payload = json.dumps([{"id": e["id"], "name": e["name"], "steps": e.get("ins") or []} for e in batch], ensure_ascii=False, indent=1)
            prompt = PROMPT.format(targets=", ".join(f"{LANGS[l]} ({l})" for l in targets), codes=", ".join(targets), src=LANGS[src], payload=payload)
            left = len({e["id"] for e in queue})
            print(f"[лишилось {left + len(batch)} з {len(pending)}] {src}→{','.join(targets)}, {len(batch)} шт. …", end=" ", flush=True)
            try:
                text, c = call_claude(prompt, args); cost += c or 0
                res = extract_json(text)
            except LimitReached as e:
                print("\nЛіміт підписки вичерпано — зупиняюсь. Прогрес збережено, запусти скрипт пізніше.\n  " + str(e))
                break
            except (RuntimeError, ValueError, json.JSONDecodeError) as e:
                res, err = {}, str(e)
                print(f"помилка: {err}")
            ok = 0
            for e in batch:
                tr = res.get(e["id"]) if isinstance(res, dict) else None
                missing = []
                for l in targets:
                    why = valid((tr or {}).get(l), e, l)
                    if why: missing.append(f"{l}: {why}")
                    else: data[l]["items"][e["id"]] = {"n": tr[l]["n"].strip(), "i": [x.strip() for x in tr[l]["i"]]}
                if missing:
                    attempts[e["id"]] = attempts.get(e["id"], 0) + 1
                    if attempts[e["id"]] < args.tries: queue.append(e)  # повторимо окремо пізніше
                    else: failed[e["id"]] = "; ".join(missing)
                else: ok += 1
            for l in targets: save_atomic(files[l], data[l])
            if res: print(f"готово {ok}/{len(batch)}")
            time.sleep(args.pause)
    except KeyboardInterrupt:
        print("\nПерервано. Прогрес збережено.")
    print(f"\nЧас: {int(time.time() - t0)} с." + (f" Оцінка вартості за даними Claude Code: ${cost:.2f} (за підпискою не списується)." if cost else ""))
    report()
    if failed:
        print("Не вдалося перекласти (запусти ще раз або з --redo):")
        for k, v in failed.items(): print(f"  {k}: {v}")


if __name__ == "__main__":
    main()
