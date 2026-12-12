screen location_deepdive:
    # on "show" action [Hide("toggle_info"), Hide("maptest_buttons")]

    add "map_blurred.png":
        zoom 0.53
        align(0.5,0.5)

    add "gui/map_frame_top.png" zoom 1.2 align(0.5,0.0)
    add "gui/map_frame_top.png" zoom 1.2 align(0.5,0.0) rotate 180 yoffset 340
    add "gui/map_frame_side.png" zoom 1.2 align(1.0,0.5)
    add "gui/map_frame_side.png" zoom 1.2 align(0.0,0.5) rotate 180 xoffset -545


    frame:
        background '#fff'
        xysize (2300, 1200)
        align (0.5, 0.5)

        at location_popup

        vbox:
            xfill True
            add "banner size.png" xalign 0.5 
            text "[location]" color '#000'
    
        
        
        
        
        
        
        
        textbutton _("Return"):
            text_color '#000'
            action Return()
            text_size 30
            align (0.0,1.0)
        