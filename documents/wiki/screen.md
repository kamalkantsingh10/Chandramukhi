# screen: AMOLED with touch

[← Home](Home.md)

Her face and her menus.

- **Connects:** Picture over HDMI, touch over USB. External 5 V through a split cable if it draws too much.
- **Built in:** Story 1.2
- **Code:** `chandra/hardware/screen.py`
- **Demo:** `demo/screen.py`

**Status:** `planned` = agreed, not built · `works` = built and tested on the real hardware

| Function | What it does | Status |
| --- | --- | --- |
| [`screen.show_page`](#screenshow_page) | Shows a web page full-screen. Her final interface is such a page. | planned |
| [`screen.show_text`](#screenshow_text) | Shows a short text in large letters. | planned |
| [`screen.set_brightness`](#screenset_brightness) | Sets the brightness. | planned |
| [`screen.on`](#screenon) | Turns the picture on. | planned |
| [`screen.off`](#screenoff) | Turns the picture off. | planned |
| [`screen.on_touch`](#screenon_touch) | Tells you when the screen is touched. | planned |

## Good to know

- **Not certain yet:** whether this screen lets the Pi change its brightness. Story 1.2 finds out.

<a id="screenshow_page"></a>

## screen.show_page(address)

Shows a web page full-screen. Her final interface is such a page.

- **You give it:** `address`: the page to show
- **You get back:** nothing

```python
screen.show_page("http://localhost:8000")
```

<a id="screenshow_text"></a>

## screen.show_text(text)

Shows a short text in large letters.

- **You give it:** `text`: what to show
- **You get back:** nothing

```python
screen.show_text("Namaste, Kamal!")
```

<a id="screenset_brightness"></a>

## screen.set_brightness(percent)

Sets the brightness.

- **You give it:** `percent`: 0 to 100
- **You get back:** nothing
- **Later, you could say:** "Dim the screen."

```python
screen.set_brightness(60)
```

<a id="screenon"></a>

## screen.on()

Turns the picture on.

- **You give it:** nothing
- **You get back:** nothing
- **Later, you could say:** "Wake up."

```python
screen.on()
```

<a id="screenoff"></a>

## screen.off()

Turns the picture off.

- **You give it:** nothing
- **You get back:** nothing
- **Later, you could say:** "Screen off."

```python
screen.off()
```

<a id="screenon_touch"></a>

## screen.on_touch(callback)

Tells you when the screen is touched.

- **You give it:** `callback`: your function; it gets the place and the kind of touch (tap, hold or drag)
- **You get back:** nothing

```python
screen.on_touch(show_touch)
```
