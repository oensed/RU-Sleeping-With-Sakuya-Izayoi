
transform tilt:
    subpixel True
    zoom 0.375 align(0.5, 0.1)
    pause 2
    easein_quad 0.2 yalign 0.09
    easeout_quad 0.2 yalign 0.1
    easein_quad 0.2 yalign 0.09
    easeout_quad 0.2 yalign 0.1

label splashscreen:
    # One-time-only define
    if persistent.first_run == None:
        python:
            preferences.set_volume("sound", 1.0)
            persistent.first_run = True
    
    scene black
    show sakuyasalad4 at tilt:
            
    show text "{size=50}Эта игра — неофициальная фанатская игра по вселенной Touhou Project.\n\nTouhou Project принадлежит Team Shanghai Alice,\nПожалуйста, поддержите официальные релизы.{/size}":
        yalign 0.6
    with dissolve
    
    pause 4
    
    hide text 
    hide sakuyasalad4
    with dissolve
    
    pause 0.5
    
    scene sakuyabed1 with dissolve
    
    return
    