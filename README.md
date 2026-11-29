# Listy i słowniki

Przechowywanie wielu wartości
i liczenie rzeczy.

## Zadanie

Uzupełnij funkcje w pliku `kolekcje.py`.

1. **`parzyste(liczby)`**
   Zwraca nową listę z samymi
   parzystymi liczbami, w tej samej
   kolejności.

2. **`bez_powtorzen(lista)`**
   Usuwa duplikaty, ale **zachowuje
   kolejność** pierwszych wystąpień.
   `[3, 1, 3, 2, 1]` → `[3, 1, 2]`

3. **`policz_slowa(tekst)`**
   Zwraca słownik
   `{słowo: ile_razy}`.
   Wielkość liter się nie liczy,
   słowa dzielą spacje.
   `"Ala ma kota ala"` →
   `{"ala": 2, "ma": 1, "kota": 1}`

4. **`najczestsze(tekst)`**
   Zwraca najczęstsze słowo.
   Przy remisie wygrywa to, które
   pojawiło się wcześniej.

## Sprawdź się

```
python -m unittest
```

## Podpowiedź

Czemu `list(set(lista))` nie wystarczy
w zadaniu 2? Zapytaj tutora.
