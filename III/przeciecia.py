def direction(a, b, c):
    return (c[0] - a[0]) * (b[1] - a[1]) - (b[0] - a[0]) * (c[1] - a[1])

def on_segment(a, b, c):
    if min(a[0], b[0]) <= c[0] <= max(a[0], b[0]) and min(a[1], b[1]) <= c[1] <= max(a[1], b[1]):
        return True
    return False

def segments_intersect(p1, p2, p3, p4):
    d1 = direction(p3, p4, p1)
    d2 = direction(p3, p4, p2)
    d3 = direction(p1, p2, p3)
    d4 = direction(p1, p2, p4)

    if ((d1>0 and d2<0) or (d1<0 and d2>0)) and ((d3>0 and d4<0) or (d3<0 and d4>0)):
        return True
    
    if d1==0 and on_segment(p3, p4, p1):
        return True
    if d2==0 and on_segment(p3, p4, p2):
        return True
    if d3==0 and on_segment(p1, p2, p3):
        return True
    if d4==0 and on_segment(p1, p2, p4):
        return True
    
    return False



def run_tests():
    # 1. Przypadek ogólny: Odcinki przecinają się w kształcie litery X
    assert segments_intersect((1, 1), (10, 10), (1, 10), (10, 1)) == True, "Błąd w teście 1"

    # 2. Brak przecięcia: Odcinki są równoległe
    assert segments_intersect((1, 1), (10, 1), (1, 2), (10, 2)) == False, "Błąd w teście 2"

    # 3. Brak przecięcia: Odcinki się mijają (nie są równoległe)
    assert segments_intersect((0, 0), (5, 5), (6, 0), (10, 0)) == False, "Błąd w teście 3"

    # 4. Przypadek brzegowy: Odcinki współliniowe, nachodzące na siebie
    assert segments_intersect((0, 0), (10, 0), (5, 0), (15, 0)) == True, "Błąd w teście 4"

    # 5. Przypadek brzegowy: Odcinki współliniowe, ale brak punktów wspólnych
    assert segments_intersect((0, 0), (10, 0), (11, 0), (20, 0)) == False, "Błąd w teście 5"

    # 6. Przypadek brzegowy: Koniec jednego odcinka leży dokładnie na drugim (litera T)
    assert segments_intersect((0, 0), (10, 0), (5, 0), (5, 10)) == True, "Błąd w teście 6"

    # 7. Przypadek brzegowy: Odcinki stykają się tylko jednym, wspólnym końcem
    assert segments_intersect((1, 1), (5, 5), (5, 5), (10, 1)) == True, "Błąd w teście 7"
    
    # 8. Przypadek brzegowy: Odcinek 2 zawiera się w całości w Odcinku 1
    assert segments_intersect((0, 0), (10, 10), (2, 2), (5, 5)) == True, "Błąd w teście 8"

    print("Wszystkie testy zakończone sukcesem! Algorytm działa poprawnie.")

# Uruchomienie testów
run_tests()