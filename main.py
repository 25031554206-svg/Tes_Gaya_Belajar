from kivymd.app import MDApp
from kivymd.uix.screenmanager import ScreenManager
from kivy.core.text import LabelBase
from kivy.core.window import Window
Window.maximize()

from screens.screens import*


class WindowManager(ScreenManager):
    pass

class PersonaQuest(MDApp):
    def build(self):
        self.wm = WindowManager()
        screens = [
            Gayabel(name="gayabel"),
            Visual(name="visual"),
            Auditori(name="auditori"),
            Kinestetik(name="kinestetik"),
            Panduangb(name="panduangb"), 
            Tesgb(name="tesgb"),
            Hasilgb(name="hasilgb"),
        ]
        for screen in screens:
            self.wm.add_widget(screen)
        return self.wm
    
    def reset_tes(self):
        tes_page = self.wm.get_screen("tesgb")
        tes_page.current_question = 0
        tes_page.score = {"V": 0, "A": 0, "K": 0}
        tes_page.load_question()

if __name__ == "__main__":
    LabelBase.register(name="TTSlabs", fn_regular="kv/assets/fonts/TTSlabsTrial-Bold.otf")
    LabelBase.register(name="Monradok", fn_regular="kv/assets/fonts/MonradokTrial-Regular.otf")
    LabelBase.register(name="Glacial", fn_regular="kv/assets/fonts/Glacial-Indifference.otf")
    PersonaQuest().run()






