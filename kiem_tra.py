
from li_xi import route_count


def test_route_count():
    assert route_count(0) == 1
    assert route_count(1) == 1
    assert route_count(2) == 2
    assert route_count(3) == 3
    assert route_count(4) == 5
    assert route_count(5) == 8
    assert route_count(10) == 89
    assert route_count(40) == 165580141
    assert route_count(80) == 37889062373143906

    assert route_count(-1) == 0
    assert route_count(-5) == 0

    print("Tat ca cac test deu thanh cong!")


if __name__ == "__main__":
    test_route_count()
