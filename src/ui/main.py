import gi
gi.require_version("Gtk", "4.0")
from gi.repository import Gtk, Gdk

CSS = b"""
window { background: #080d18; }
.main { background: #080d18; padding: 22px; }
.status { color: #8ca5c5; font-size: 13px; }
.brand { color: #f0f7ff; font-size: 36px; font-weight: bold; }
.subtitle { color: #65dfff; font-size: 11px; }
.heading { color: #edf5ff; font-size: 23px; font-weight: bold; }
.section { color: #9db4d1; font-size: 13px; font-weight: bold; }
.app {
    background: #14243a; color: #eaf5ff;
    border: 1px solid #254969; border-radius: 18px;
    padding: 20px 8px; font-size: 15px;
}
.app:hover { background: #1b3853; }
.panel {
    background: #101c2d; border: 1px solid #24415c;
    border-radius: 18px; padding: 16px;
}
.nav { background: #14243a; border-radius: 16px; padding: 8px; }
.nav button {
    background: transparent; color: #80dfff;
    border: none; font-size: 17px;
}
.action {
    background: #18334c; color: #eaf5ff;
    border: 1px solid #315572; border-radius: 12px;
    padding: 12px;
}
.info { color: #83dafa; font-size: 12px; }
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

        self.win = Gtk.ApplicationWindow(application=self)
        self.win.set_title("NOVA OS 0.2")
        self.win.set_default_size(430, 850)
        self.win.set_resizable(True)

        root = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=14)
        root.add_css_class("main")

        status = Gtk.Label(label="09:41     ●●●     Wi-Fi     100%")
        status.set_xalign(0)
        status.add_css_class("status")
        root.append(status)

        self.stack = Gtk.Stack()
        self.stack.set_transition_type(
            Gtk.StackTransitionType.SLIDE_LEFT_RIGHT
        )
        self.stack.set_transition_duration(200)

        self.stack.add_named(self.home_page(), "home")
        self.stack.add_named(self.control_page(), "control")
        self.stack.add_named(self.settings_page(), "settings")

        root.append(self.stack)

        nav = Gtk.Box(
            orientation=Gtk.Orientation.HORIZONTAL,
            spacing=8
        )
        nav.add_css_class("nav")

        for symbol, page in [
            ("⌂", "home"),
            ("◉", "control"),
            ("⚙", "settings")
        ]:
            button = Gtk.Button(label=symbol)
            button.set_hexpand(True)
            button.connect(
                "clicked",
                lambda btn, p=page: self.stack.set_visible_child_name(p)
            )
            nav.append(button)

        root.append(nav)
        self.win.set_child(root)
        self.win.present()

    def heading(self, title, subtitle):
        box = Gtk.Box(
            orientation=Gtk.Orientation.VERTICAL,
            spacing=5
        )
        label = Gtk.Label(label=title)
        label.set_xalign(0)
        label.add_css_class("heading")
        box.append(label)

        sub = Gtk.Label(label=subtitle)
        sub.set_xalign(0)
        sub.add_css_class("subtitle")
        box.append(sub)
        return box

    def home_page(self):
        page = Gtk.Box(
            orientation=Gtk.Orientation.VERTICAL,
            spacing=18
        )

        page.append(self.heading("NOVA", "THE FUTURE IS YOURS"))

        welcome = Gtk.Label(label="Bienvenue dans votre espace.")
        welcome.set_xalign(0)
        welcome.add_css_class("section")
        page.append(welcome)

        grid = Gtk.Grid()
        grid.set_column_spacing(12)
        grid.set_row_spacing(12)

        self.app_info = Gtk.Label(label="SYSTEM ONLINE")
        self.app_info.add_css_class("info")
        self.app_info.set_wrap(True)

        apps = [
            ("◈", "Browser"),
            ("▣", "Gallery"),
            ("♫", "Music"),
            ("⚙", "Settings"),
            ("✉", "Messages"),
            ("▦", "Files")
        ]

        for i, (symbol, name) in enumerate(apps):
            button = Gtk.Button(label=f"{symbol}\n{name}")
            button.add_css_class("app")
            button.set_hexpand(True)
            button.set_vexpand(True)
            button.connect(
                "clicked",
                self.app_clicked,
                name
            )
            grid.attach(button, i % 2, i // 2, 1, 1)

        page.append(grid)

        panel = Gtk.Box(
            orientation=Gtk.Orientation.VERTICAL,
            spacing=10
        )
        panel.add_css_class("panel")

        panel.append(Gtk.Label(label="NOVA SYSTEM"))
        panel.append(self.app_info)
        page.append(panel)

        return page

    def app_clicked(self, button, name):
        if name == "Settings":
            self.stack.set_visible_child_name("settings")
        else:
            self.app_info.set_text(
                name + " : module en développement."
            )

    def control_page(self):
        page = Gtk.Box(
            orientation=Gtk.Orientation.VERTICAL,
            spacing=16
        )
        page.append(self.heading(
            "Contrôle",
            "NOVA CONTROL CENTER"
        ))

        grid = Gtk.Grid()
        grid.set_column_spacing(10)
        grid.set_row_spacing(10)

        self.switches = {}

        for i, name in enumerate([
            "Wi-Fi", "Bluetooth", "Mode avion", "Ne pas déranger"
        ]):
            panel = Gtk.Box(
                orientation=Gtk.Orientation.HORIZONTAL,
                spacing=8
            )
            panel.add_css_class("panel")

            label = Gtk.Label(label=name)
            label.set_wrap(True)
            label.set_xalign(0)
            label.set_hexpand(True)

            toggle = Gtk.Switch()
            toggle.set_active(name in ["Wi-Fi"])
            self.switches[name] = toggle

            panel.append(label)
            panel.append(toggle)
            grid.attach(panel, i % 2, i // 2, 1, 1)

        page.append(grid)

        page.append(Gtk.Label(label="LUMINOSITÉ"))

        brightness = Gtk.Scale.new_with_range(
            Gtk.Orientation.HORIZONTAL, 0, 100, 1
        )
        brightness.set_value(75)
        page.append(brightness)

        page.append(Gtk.Label(label="VOLUME"))

        volume = Gtk.Scale.new_with_range(
            Gtk.Orientation.HORIZONTAL, 0, 100, 1
        )
        volume.set_value(60)
        page.append(volume)

        note = Gtk.Label(
            label="Réglages simulés : aucun matériel n'est encore piloté."
        )
        note.set_wrap(True)
        note.add_css_class("info")
        page.append(note)

        return page

    def settings_page(self):
        page = Gtk.Box(
            orientation=Gtk.Orientation.VERTICAL,
            spacing=14
        )
        page.append(self.heading(
            "Paramètres",
            "NOVA SYSTEM CONFIGURATION"
        ))

        for title, description in [
            ("Appareil", "Informations sur NOVA OS"),
            ("Affichage", "Thème, luminosité et interface"),
            ("Réseau", "Wi-Fi et connexions"),
            ("Sécurité", "Verrouillage et confidentialité"),
            ("Stockage", "Espace disponible"),
            ("À propos", "NOVA OS version 0.2")
        ]:
            panel = Gtk.Box(
                orientation=Gtk.Orientation.VERTICAL,
                spacing=5
            )
            panel.add_css_class("panel")

            label = Gtk.Label(label=title)
            label.set_xalign(0)
            label.add_css_class("section")

            desc = Gtk.Label(label=description)
            desc.set_xalign(0)
            desc.add_css_class("info")

            panel.append(label)
            panel.append(desc)
            page.append(panel)

        return page

app = NovaApp()
app.run(None)
