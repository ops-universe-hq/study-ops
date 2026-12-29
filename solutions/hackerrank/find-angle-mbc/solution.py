from math import atan2, degrees
ab, bc = int(input()), int(input())
angle = degrees(atan2(ab,bc))
print(str(int(angle+0.5))+chr(176))
