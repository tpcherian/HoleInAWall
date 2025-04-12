from cmu_graphics import * 

def onAppStart(app):
    app.cx = 200
    app.cy = 200
    app.cborder = None
    app.fill = 'cyan'

def redrawAll(app):
    drawCircle(app.cx,app.cy,40, fill = app.fill, border = app.cborder)
    drawLabel('Moving Dot',200,30,size=16)
    drawLabel('Press and hold arrows to move the dot',200,50)
    drawLabel("Press and hold b to draw the dot's border",200,70)
    

def onKeyHold(app, keys):
    if 'right' in keys and 'left' not in keys:
        app.fill = 'lightGreen'
        app.cx += 5
    elif 'left' in keys and 'right' not in keys:
        app.cx -= 5
        app.fill = 'lightGreen'
    if 'up' in keys and 'down' not in keys:
        app.cy -= 5
        app.fill = 'lightGreen'
    elif 'down' in keys and 'up' not in keys:
        app.cy += 5
        app.fill = 'lightGreen'
    if 'b' in keys:
        app.cborder = 'black'

def onKeyRelease(app, key):
    if 'b' == key:
        app.cborder = None
    if 'up' == key:
        app.fill = 'cyan'
    if 'down' == key:
        app.fill = 'cyan'
    if 'right' == key:
        app.fill = 'cyan'
    if 'left' == key:
        app.fill = 'cyan'
    pass

def main():
    runApp()

main()