mod = 0
led_sayisi = 150

strip = neopixel.create(DigitalPin.P8, led_sayisi, NeoPixelMode.RGB)
strip.set_brightness(40)

def beyaz_yak():
    global mod
    mod = 1
    strip.show_color(neopixel.colors(NeoPixelColors.WHITE))

input.on_button_pressed(Button.A, beyaz_yak)

def yesil_yak():
    global mod
    mod = 2
    strip.show_color(neopixel.colors(NeoPixelColors.GREEN))

input.on_button_pressed(Button.B, yesil_yak)

def rainbow_baslat():
    global mod
    mod = 3
    strip.show_rainbow(1, 360)

input.on_logo_event(TouchButtonEvent.PRESSED, rainbow_baslat)

def on_forever():
    if mod == 3:
        strip.rotate(1)
        strip.show()
        basic.pause(50)
    else:
        basic.pause(20)

basic.forever(on_forever)