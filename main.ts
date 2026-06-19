input.onButtonPressed(Button.A, function () {
    mod = 1
    strip.showColor(neopixel.colors(NeoPixelColors.White))
})
input.onButtonPressed(Button.B, function () {
    mod = 2
    strip.showColor(neopixel.colors(NeoPixelColors.Green))
})
input.onLogoEvent(TouchButtonEvent.Pressed, function () {
    mod = 3
    strip.showRainbow(1, 360)
})
let mod = 0
let strip: neopixel.Strip = null
let led_sayisi = 150
strip = neopixel.create(DigitalPin.P8, led_sayisi, NeoPixelMode.RGB)
strip.setBrightness(40)
basic.forever(function () {
    if (mod == 3) {
        strip.rotate(1)
        strip.show()
        basic.pause(50)
    } else {
        basic.pause(20)
    }
})
