################################################################################
##
## Zoom Viewport for Ren'Py by Feniks (feniksdev.itch.io / feniksdev.com)
## v1.0
##
################################################################################
## This file contains an example screen demonstrating how to use the
## zoom_viewport screen language statement. You are free to delete this
## file if you don't need the examples; all the backend code is in
## 01_zoom_viewport.rpy and multitouch_common.rpy.
##
## To see the example zoom viewport screen, jump to the included
## test_zoom_vp label e.g.
##
# label start:
#     jump test_zoom_vp
##
## Leave a comment on the tool page on itch.io if you run into any issues.
################################################################################

transform compassTilt:
    xanchor 0.5 yanchor 0.5
    parallel:
        ease 3 rotate 20
        ease 3.5 rotate -10
        ease 3.0 rotate 10
        ease 4.0 rotate 0

        repeat

transform showName:
    on show:
        parallel:
            alpha 0.0 
            ease 1.0 alpha 1.0

        parallel:
            yoffset -200
            ease 1.5 yoffset 0

init python:
    # This function automatically triggers whenever the scroll position changes
    def on_viewport_scroll(new_value):
        # Update a variable, trigger an event, or print to console
        store.user_is_scrolling = True
        
        # Optional: Force Ren'Py to refresh the screen layout if needed
        renpy.restart_interaction()

# Define the variable globally
default user_is_scrolling = False

default testSens = True
screen test_zoom_vp_screen():

    #add "#28282d"

    if user_is_scrolling == True:
        sensitive False
    else:
        sensitive testSens

    frame:
        background '#1c4376'
        xysize (2560, 1440)
        padding (0, 0) align (0.5, 0.5)
        has side 'c b r'
        ## This is declared like a viewport, except it's called zoom_viewport
        zoom_viewport:
            ## The zoom_viewport takes all the standard viewport properties,
            ## like draggable, xinitial/yinitial, child_size, arrowkeys, etc.
            ## However, it does *not* take the scrollbars property; you will
            ## need to add any scrollbars manually as shown.
            xysize (2560, 1440)
            draggable True
            ## This ID is used for the scrollbars, and also for the zoom
            ## in/out buttons.
            id "zoom_vp"
            ## The mousewheel property has the special "zoom" value, which
            ## means the mousewheel will be used for zooming! You can still
            ## use the mousewheel normally by providing other values (e.g. True,
            ## "horizontal") and just use buttons or pinch zoom for zooming.
            mousewheel "zoom"
            ## Note! If you would like to use yadjustment/xadjustment arguments
            ## to remember the value of those adjustments, you may want to use
            ## a MyAdjustment() object rather than ui.adjustment() if you're
            ## on a version <8.3.0. The MyAdjustment object includes the
            ## argument restart_interaction_at_range, which can be set to True
            ## so any scroll bars will adjust their size as the viewport zooms
            ## in/out. MyAdjustment otherwise works the same as ui.adjustment
            ####################################################################
            ## The following are zoom_viewport-specific properties.
            ####################################################################
            ## This controls how much the zoom changes when zooming in/out.
            ## So, a value of 0.2 means zooming in from 1.0 will take you to
            ## 1.2x zoom, and zooming out from 1.0 will take you to 0.8x zoom.
            zoom_amount 0.2
            ## This controls how fast the zoom changes when zooming in/out. In
            ## general, this is how long it takes to zoom one zoom_amount.
            ## So, if zoom_amount is 0.5 and zoom_speed is 1.0, it will take
            ## 1 second to zoom from 1.0 to 1.5x zoom, from 1.0 to 0.5, etc.
            zoom_speed 0.2
            ## By default, zoom_min is already None. This means the minimum
            ## zoom only lets you zoom out such that the entire viewport
            ## contents are visible at once. You can set this to a specific
            ## number instead, like 0.5, to limit how far you can zoom out.
            ## If the player should only zoom in, not out, set this to 1.0.
            zoom_min None
            ## This is how far you can zoom in. It's 2.0 by default, aka
            ## twice as large.
            zoom_max 3.0
            ## By default, the zoom starts at 1.0. You can change this to
            ## start at a different zoom level. If you want it to start
            ## at whatever zoom_min is calculated to be, just set it to 0.0.
            start_zoom 1.0
            ## If the child of the viewport doesn't fill the viewport in one
            ## dimension (e.g. if it's fully zoomed out), this controls how
            ## the child is aligned in the viewport. (0.5, 0.5) means it will
            ## be centered in whichever dimension it doesn't fill. By default
            ## this is None, aka no adjustments are made to alignment.
            zoom_align (0.5, 0.5)
            ## This is a function that can modify the zoom_amount based on the
            ## percentage of the maximum zoom level. It's called with one
            ## argument, the % between zoom min and max, and is expected to
            ## return a number (generally between 0 and 1, but can be greater
            ## than 1) which will be multiplied by the zoom amount and added
            ## to it. So, with this function, the zoom amount will be close to
            ## 0.2 when the zoom level is at its minimum (around 0.4x) and close
            ## to 0.4 when the zoom level is near its maximum (3.0x). Typically
            ## going from 2.5x-3.0x feels like a much smaller difference than
            ## something like 0.5x-1.0x, so this function adjusts the amount to
            ## help it feel responsive at different zoom levels.
            zoom_curve _warper.easeout_cubic
            ## Here's another example you can try. It's defined in a python
            ## block below this screen.
            # zoom_curve example_zoom_curve
            ## This is a callable (e.g. a function) which will be called
            ## whenever the zoom changes. It will be passed the old zoom level,
            ## the new zoom level, and the ZoomViewport object itself.
            ## It's declared in a python block below this screen.
            
            # zoom_callback example_zoom_callback
            
            ## This is a callable (e.g. a function) which will be called
            ## whenever the position of the viewport changes. It will be passed
            ## the current xadjustment and yadjustment values, and the
            ## ZoomViewport object itself. It's declared in a python block
            ## below this screen.
            
            # position_callback example_position_callback

            use maptest
            
        bar value XScrollValue("zoom_vp") xalign 0.5
        vbar value YScrollValue("zoom_vp") yalign 0.5

    # if not renpy.get_screen("location_deepdive"):
    add "compass.png" zoom 0.7 xoffset 300 yoffset 300 at compassTilt
        
    add "gui/map_frame_top.png" zoom 1.2 align(0.5,0.0)
    add "gui/map_frame_top.png" zoom 1.2 align(0.5,0.0) rotate 180 yoffset 340
    add "gui/map_frame_side.png" zoom 1.2 align(1.0,0.5)
    add "gui/map_frame_side.png" zoom 1.2 align(0.0,0.5) rotate 180 xoffset -545

    # if not renpy.get_screen("location_deepdive"):
    add "gui/map_name.png" align(1.0, 1.0) offset(-100, -100) zoom 0.9 at showName


    # vbox:
        # xalign 1.0 yalign 0.5
        # textbutton "Zoom in" action VPZoom("zoom_vp", "in")
        # textbutton "Zoom out" action VPZoom("zoom_vp", "out")

    # textbutton "Return" action Return()

##################################################

default location = "Nowhere"

transform starHover:
    zoom 0.53
    anchor (0.5,0.5)
    # xoffset -550
    
    on hover:
        linear 4 rotate 360
        rotate 0
        repeat
    on idle:
        linear 0.05 rotate 0

screen maptest():
    style_prefix "maptest"
    
    add "map.png":
        zoom 0.53
        align(0.5,0.5)
        # xoffset -550

    use maptest_buttons

screen maptest_buttons():


    button:
        image "gui/star_yellow.png"
        at starHover
        xpos 1208
        ypos 575
        padding (57,57,57,57) 
        xysize(200,200)

        if renpy.variant("pc") or renpy.variant("web"):
            hovered [Show("location_info"), SetVariable("location", "Here")]
            unhovered Hide("location_info")
            action [ShowMenu("location_deepdive"), SetVariable("location", "Here")]

        else:
            action [ToggleScreen("location_info"), SetVariable("location", "Here")]

    button:
        image "gui/star_yellow.png"
        at starHover
        xpos 1475
        ypos 370
        padding (57, 57, 57, 57) 
        xysize(200,200)

        if renpy.variant("pc") or renpy.variant("web"):
            hovered [Show("location_info"), SetVariable("location", "There")]
            unhovered Hide("location_info")
            action [ShowMenu("location_deepdive"), SetVariable("location", "There")]

        else:
            action ToggleScreen("location_info")


    button:
        image "gui/star_yellow.png"
        at starHover
        xpos 1050
        ypos 1050
        padding (57, 57, 57, 57) 
        xysize(200,200)

        if renpy.variant("pc") or renpy.variant("web"):
            hovered [Show("location_info"), SetVariable("location", "Other")]
            unhovered Hide("location_info")
            action [ShowMenu("location_deepdive"), SetVariable("location", "Other")]

        else:
            action [ToggleScreen("location_info"), SetVariable("location", "Other")]

    # $ tooltip = GetTooltip()

    # if tooltip:

        # nearrect:
            # focus "tooltip"
            # prefer_top True

            # frame:
                # xalign 0.5
                #text tooltip


style maptest_textbutton:
    hover_color '#ffff'

transform location_popup:
    on show:
        parallel:
            yoffset -100
            ease 0.5 yoffset 0
        parallel:
            alpha 0.0
            ease 0.25 alpha 1.0
    
    on hide:
        parallel:
            yoffset 0
            ease 0.5 yoffset -100
        parallel:
            alpha 1.0
            ease 0.25 alpha 0.0

init python:
    def get_displayable_size(displayable):
        # Passes the displayable into Ren'Py's rendering engine
        w, h = renpy.render(displayable, config.screen_width, config.screen_height, 0, 0).get_size()
        return int(w), int(h)

screen location_info:
    style_prefix "locSmall"
    frame:
        background '#fff'
        xsize 650
        # xysize (900, 500)
        
        pos renpy.get_mouse_pos()
        if renpy.get_mouse_pos()[0] <= (config.screen_width/2):
            xoffset -700
        elif renpy.get_mouse_pos()[0] >= (config.screen_width/2):
            xoffset 50
        else:
            xoffset 0

        if renpy.get_mouse_pos()[1] >= (config.screen_height/2):
            yoffset -200
        elif renpy.get_mouse_pos()[1] <= (config.screen_height/2):
            yoffset 50
        else:
            yoffset 0

        vbox:
            xalign 0.5
            spacing 7
            add "gui/thumbnails/thumb_1.png"
            text "[location]" size 30

            if location == "Here":
                text "This is a fuckass place that no one really likes but it's g so it's fine lmfao fuck my stupid baka life"
            else:
                text "Empty"

        at location_popup

style locSmall_text:
    color '#000'
    size 25

######################################################

## Variables to avoid showing the same message too often.
default zoom_vp_notified_area_zoom = False
default zoom_vp_notified_coord_change = False
'''
init python:

    def example_zoom_callback(old_zoom, new_zoom, zoom_vp):
        """
        An example Zoom Viewport callback function. It's called whenever the
        zoom level changes.

        In this example, there is first a check which will notify the user when
        they hit the maximum or minimum zoom levels.

        There is also a check if the player has zoomed in on certain
        coordinates.
        """
        if old_zoom != new_zoom and (
                ((new_zoom + myconfig.ZOOM_COMPARISON_BUFFER) >= zoom_vp.zoom_max
                    and old_zoom < new_zoom
                    and old_zoom + myconfig.ZOOM_COMPARISON_BUFFER < zoom_vp.zoom_max)
                or ((new_zoom - myconfig.ZOOM_COMPARISON_BUFFER) <= zoom_vp.zoom_min
                    and old_zoom > new_zoom
                    and old_zoom - myconfig.ZOOM_COMPARISON_BUFFER > zoom_vp.zoom_min)):
            ## Hit a limit
            renpy.notify("Callback: You've hit the zoom limit!")
            renpy.set_screen_variable("showTitle", True)
            
        else:
            renpy.set_screen_variable("showTitle", False)

        ## Check if certain coordinates are visible when zooming in past zoom
        ## 2.0x. You can get these coordinates when in developer mode by
        ## hovering the desired location inside the viewport and hitting the
        ## "p" key to copy them to the clipboard. The coordinates are the top
        ## left corner and the bottom right corner so we can be sure a specific
        ## area is on-screen.
        is_visible = (zoom_vp.showing_coords(0.66, 0.67)
            and zoom_vp.showing_coords(0.83, 0.83))
        if is_visible and old_zoom < new_zoom and new_zoom > 2.0:
            ## You could use this to display a special screen or tooltip, for
            ## example, if the player zoomed into a location on an area map,
            ## or even to take them to an entirely new screen.
            renpy.notify("Zoomed in on the special area!")
        

        return ## If this function returns anything, it will end the interaction

    def example_position_callback(x, y, zoom_vp):
        """
        An example Zoom Viewport position callback function. It's called
        whenever the position of the viewport changes.

        In this example, we use the coordinates from the example_zoom_callback
        and check if the player has adjusted the viewport so they're visible
        while being zoomed in past a certain level.
        """
        if zoom_vp.zoom <= 2.0:
            ## Avoid checking for coordinates if we're not zoomed in enough
            return

        ## This check is if more than 90% of the area defined by the provided
        ## coordinates (which are the top left corner and bottom right corner)
        ## is visible in the viewport. This is a little less strict that the
        ## check in the zoom callback, which requires both coordinates to be
        ## visible. This check does not.
        is_visible = zoom_vp.pct_area_in_view(0.66, 0.67, 0.83, 0.83) > 0.9
        if is_visible and not store.zoom_vp_notified_coord_change:
            ## This notify will be called multiple times as the player
            ## adjusts the viewport while the area is visible. So make sure
            ## it's okay for the action to happen multiple times, or add a
            ## check to only do it once. That's what the
            ## zoom_vp_notified_coord_change does.
            renpy.notify("Moved the viewport to the special area!")
            store.zoom_vp_notified_coord_change = True
            return
        elif not is_visible:
            store.zoom_vp_notified_coord_change = False

        ## Alternatively, if the provided area is taking up more than 80% of the
        ## available viewport area, this will also trigger a special message.
        is_visible = zoom_vp.pct_area_of_viewport(0.66, 0.67, 0.83, 0.83) > 0.8
        if is_visible and not store.zoom_vp_notified_area_zoom:
            renpy.notify("Special area is taking up most of the viewport!")
            store.zoom_vp_notified_area_zoom = True
        elif not is_visible:
            store.zoom_vp_notified_area_zoom = False



    def example_zoom_curve(n):
        """
        An example zoom curve function. This function is called with the
        percentage of the zoom level between the minimum and maximum zoom
        levels. It should return a number which will be multiplied by the
        zoom amount and added to it.
        """
        ## This is just an easeout_cubic curve, but multiplied by 3 for a
        ## stronger effect.
        return _warper.easeout_cubic(n) * 3.0
'''