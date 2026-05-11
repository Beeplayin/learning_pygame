x = 3
y = 4

def move(coord):
    init_pos = (get_positionx(), get_positiony())
    fin_pos = (coord[0], coord[1])
    deltax = fin_pos[0]-init_pos[0]
    deltay = fin_pos[1] - init_pos[1]
    if deltax == 0:
        pass
    elif deltax > 0:
        for moves in range(deltax):
            move(East)
    elif deltax < 0:
        for moves in range(-deltax):
            move(West)
    if deltay == 0:
        pass
    elif deltay > 0:
        for moves in range(deltay):
            move(North)
    elif deltay < 0:
        for moves in range(-deltay):
            move(South)

move((x,y))