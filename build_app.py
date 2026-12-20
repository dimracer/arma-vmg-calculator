"""Сборка arma_calculator.html - один самодостаточный HTML-файл.

Читает шаблон src/app.html и данные src/data/motors.json, src/data/props.json,
внедряет данные в шаблон и записывает arma_calculator.html в корень проекта.

Запуск из корня проекта:  python build_app.py
Только стандартная библиотека.

Распространяется по лицензии GNU GPL v3.0 или новее, текст - в файле LICENSE.
"""
# SPDX-License-Identifier: GPL-3.0-or-later
import json
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
TEMPLATE = os.path.join(ROOT, "src", "app.html")
DATA = os.path.join(ROOT, "src", "data")
OUTPUT = os.path.join(ROOT, "arma_calculator.html")

MOTOR_SOURCE = "Публичная база параметров моторов"
PROP_DROP = ("rows", "fit", "ct_note")  # справочные массивы тестов - в приложение не нужны


def load(name):
    with open(os.path.join(DATA, name), encoding="utf-8") as f:
        return json.load(f)


def motor_record(m):
    """Запись мотора: имена полей совпадают с параметрами прошивки без префикса m."""
    return {
        "id": m["id"], "vendor": m["vendor"], "model": m["model"],
        "num_poles": m.get("num_poles"), "kv": m.get("kv"),
        "flux_linkage": m.get("flux_linkage"), "resistance": m.get("rs"),
        "induct_direct": m.get("ld"), "induct_quad": m.get("lq"),
        "max_current": m.get("current_a"), "power_w": m.get("power_w"),
        "flux_src": m.get("flux_src"), "rs_src": m.get("rs_src"), "l_src": m.get("l_src"),
        "source": MOTOR_SOURCE,
    }


def compact(obj):
    # "</" внутри <script> заканчивает скрипт - экранируем
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")


def main():
    with open(TEMPLATE, encoding="utf-8") as f:
        html = f.read()
    motors = [motor_record(m) for m in load("motors.json")]
    props = [{k: v for k, v in p.items() if k not in PROP_DROP} for p in load("props.json")["props"]]
    html = html.replace("__MOTORS_DB__", compact(motors)).replace("__PROPS_DB__", compact(props))
    with open(OUTPUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("arma_calculator.html: %d байт, моторов %d, пропеллеров %d" % (
        os.path.getsize(OUTPUT), len(motors), len(props)))


if __name__ == "__main__":
    main()
