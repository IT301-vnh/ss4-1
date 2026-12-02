
from functools import lru_cache


@lru_cache(maxsize=None)
def route_count(cells):
    if cells < 0:
        return 0

    if cells == 0:
        return 1

    if cells == 1:
        return 1

    return route_count(cells - 1) + route_count(cells - 2)


if __name__ == "__main__":
    print(f"Ban do 1 o: {route_count(1)} cach di")
    print(f"Ban do 2 o: {route_count(2)} cach di")
    print(f"Ban do 5 o: {route_count(5)} cach di")
    print(f"Ban do 10 o: {route_count(10)} cach di")
    print(f"Ban do 0 o (da o dich): {route_count(0)} cach di")
    print(f"Ban do 40 o: {route_count(40)} cach di")
    print(f"Ban do 80 o: {route_count(80)} cach di")
