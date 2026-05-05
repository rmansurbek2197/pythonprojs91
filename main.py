class StoryGenerator:
    def __init__(self):
        self.characters = []
        self.plot = []
        self.setting = []

    def add_character(self, name, personality):
        self.characters.append((name, personality))

    def add_plot(self, event):
        self.plot.append(event)

    def add_setting(self, location):
        self.setting.append(location)

    def generate_story(self):
        story = ""
        story += "In a land far, far away, "
        for setting in self.setting:
            story += setting + ", "
        story = story[:-2] + ",\n"
        for character in self.characters:
            story += character[0] + " was a " + character[1] + " person.\n"
        story += "One day, "
        for plot in self.plot:
            story += plot + ", "
        story = story[:-2] + ".\n"
        story += "And so, the story came to an end."
        return story

class Character:
    def __init__(self, name, personality):
        self.name = name
        self.personality = personality

class Plot:
    def __init__(self, event):
        self.event = event

class Setting:
    def __init__(self, location):
        self.location = location

generator = StoryGenerator()
generator.add_character("John", "brave")
generator.add_character("Emily", "kind")
generator.add_plot("they went on a quest")
generator.add_plot("they fought a dragon")
generator.add_setting("in a magical forest")
generator.add_setting("on a mountain")
print(generator.generate_story())

generator2 = StoryGenerator()
generator2.add_character("Bob", "strong")
generator2.add_character("Alice", "smart")
generator2.add_plot("they solved a puzzle")
generator2.add_plot("they escaped a trap")
generator2.add_setting("in a dark cave")
generator2.add_setting("in an ancient temple")
print(generator2.generate_story())