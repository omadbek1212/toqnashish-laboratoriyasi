# To‘qnashish laboratoriyasi

Bir o‘lchamli elastik va to‘liq noelastik to‘qnashishni taqqoslovchi interaktiv loyiha.

## Onlayn sahifa

GitHub Pages yoqilgach: https://omadbek1212.github.io/toqnashish-laboratoriyasi/

![Interaktiv to‘qnashish laboratoriyasi](preview.png)

## Grafiklar

### Impuls

![Impuls saqlanadi](impuls.png)

### Kinetik energiya

![Kinetik energiya](energiya.png)

### Energiya kamayishi

![Kinetik energiya kamayishi](energiya-kamayishi.png)

## Fayllar

- `index.html` — brauzerda ishlaydigan interaktiv laboratoriya
- `simulator.py` — Python hisoblash modeli
- `test_simulator.py` — asosiy fizik etalonlari bo‘yicha testlar
- `natijalar.pdf` — loyihaning hisobot versiyasi

## Ishga tushirish

Brauzerda `index.html` faylini oching. Internet kerak emas.

Python natijalarini yaratish:

```bash
python3 simulator.py
python3 -m unittest -v
```
