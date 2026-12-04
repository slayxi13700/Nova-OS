import gi
gi.require_version("Gtk", "4.0")
from gi.repository import Gtk, Gdk

CSS = b"""
window {
    background: #080d18;
}
.main {
    background: #080d18;
    padding: 22px;
}
.status {
    color: #8ca5c5;
    font-size: 13px;
}
.brand {
    color: #f0f7ff;
    font-size: 34px;
    font-weight: bold;
}
.subtitle {
    color: #65dfff;
    font-size: 12px;
    letter-spacing: 3px;
}
.section {
    color: #a9bdd8;
    font-size: 14px;
    font-weight: bold;
}
.app {
    background: #14243a;
    color: #eaf5ff;
    border: 1px solid #254969;
    border-radius: 18px;
    padding: 20px 8px;
    font-size: 15px;
}
.app:hover {
    background: #1b3853;
}
.panel {
    background: #101c2d;
    border: 1px solid #24415c;
    border-radius: 20px;
    padding: 18px;
}
.nav {
    background: #14243a;
    color: #80dfff;
    border-radius: 16px;
    padding: 12px;
}
"""

class NovaApp(Gtk.Application):
    def __init__(self):
        super().__init__(application_id="com.nova.os")

    def do_activate(self):
        provider = Gtk.CssProvider()
        provider.load_from_data(CSS)
        Gtk.StyleContext.add_provider_for_display(
            Gdk.Display.get_default(),
            provider,
            Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION
        )

        win = Gtk.ApplicationWindow(application=self)
        win.set_title("NOVA OS 0.1")
        win.set_default_size(430, 820)
        win.set_resizable(True)

        root = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=18)
        root.add_css_class("main")

        status = Gtk.Label(label="09:41     ●●●     Wi-Fi  ▰  100%")
        status.set_xalign(0)
        status.add_css_class("status")
        root.append(status)

        root.append(Gtk.Label(label=" "))

        brand = Gtk.Label(label="NOVA")
        brand.set_xalign(0)
        brand.add_css_class("brand")
        root.append(brand)

        sub = Gtk.Label(label="THE FUTURE IS YOURS")
        sub.set_xalign(0)
        sub.add_css_class("subtitle")
        root.append(sub)

        root.append(Gtk.Label(label=" "))

        section = Gtk.Label(label="APPLICATIONS")
        section.set_xalign(0)
        section.add_css_class("section")
        root.append(section)

        grid = Gtk.Grid()
        grid.set_column_spacing(12)
        grid.set_row_spacing(12)
        apps = [
            ("◈", "Browser"),
            ("▣", "Gallery"),
            ("♫", "Music"),
            ("⚙", "Settings"),
            ("✉", "Messages"),
            ("▦", "Files"),
        ]

        info = Gtk.Label(label="Bienvenue dans NOVA OS.")
        info.add_css_class("subtitle")
        info.set_wrap(True)

        for i, (symbol, name) in enumerate(apps):
            button = Gtk.Button(label=f"{symbol}\n{name}")
            button.add_css_class("app")
            button.set_hexpand(True)
            button.set_vexpand(True)
            button.connect(
                "clicked",
                lambda btn, app=name: info.set_text(
                    f"{app} — module NOVA en préparation."
                )
            )
            grid.attach(button, i % 2, i // 2, 1, 1)

        root.append(grid)

        panel = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=10)
        panel.add_css_class("panel")

        welcome = Gtk.Label(label="SYSTEM ONLINE")
        welcome.add_css_class("subtitle")
        welcome.set_xalign(0)
        panel.append(welcome)
        panel.append(info)
        root.append(panel)

        root.append(Gtk.Box())

        nav = Gtk.Label(label="⌂     ◉     ▤")
        nav.add_css_class("nav")
        nav.set_justify(Gtk.Justification.CENTER)
        root.append(nav)

        win.set_child(root)
        win.present()

app = NovaApp()
app.run(None)
